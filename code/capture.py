#!/usr/bin/env python3
"""Capture labeled training photos from the Jetson camera.

Run on the Jetson:
    python3 capture.py --camera usb              # keys in the SSH terminal: m / p / n
    python3 capture.py --camera usb --web        # ALSO a live video page in your browser (see below)
    python3 capture.py --camera csi --web

Terminal keys (no Enter needed):
    m = save current frame as METAL    p = PLASTIC    n = NEITHER    u = undo last save    q = quit

Browser mode (--web): the Jetson serves a page at http://localhost:8080 showing the live camera,
with Metal / Plastic / Neither / Undo buttons (the m, p, n, u keys work in the page too).
It only listens on the Jetson itself, so reach it with an SSH tunnel from your laptop:
    ssh -L 8080:localhost:8080 YOURUSER@YOURJETSON
then open http://localhost:8080 in your browser.

Photos go to ~/work/captures/metal, /plastic, /neither (change with --out).
Only needs OpenCV (cv2), which JetPack already includes. No PyTorch, no Flask. Python 3.6 compatible.
"""
import argparse
import json
import os
import select
import socketserver
import sys
import threading
import time
from http.server import BaseHTTPRequestHandler, HTTPServer
from urllib.parse import parse_qs, urlparse

import cv2

LABELS = {"m": "metal", "p": "plastic", "n": "neither"}

PAGE = """<!doctype html>
<html><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>Jetson capture</title>
<style>
  body { font-family: system-ui, sans-serif; background: #111; color: #eee; margin: 0; padding: 16px; text-align: center; }
  img { max-width: 100%; border-radius: 6px; background: #000; }
  .row { display: flex; gap: 10px; justify-content: center; flex-wrap: wrap; margin: 14px 0; }
  button { font-size: 18px; padding: 14px 22px; border: 0; border-radius: 8px; color: #fff; cursor: pointer; }
  .metal { background: #3b6ea8; } .plastic { background: #2f8f5b; } .neither { background: #8a6d1d; } .undo { background: #8a3b3b; }
  #msg { min-height: 1.4em; font-size: 16px; } #counts { color: #aaa; } small { color: #888; }
</style></head><body>
<img src="/stream" alt="camera stream">
<div class="row">
  <button class="metal" onclick="act('/save?label=metal')">Metal (m)</button>
  <button class="plastic" onclick="act('/save?label=plastic')">Plastic (p)</button>
  <button class="neither" onclick="act('/save?label=neither')">Neither (n)</button>
  <button class="undo" onclick="act('/undo')">Undo (u)</button>
</div>
<div id="msg">&nbsp;</div>
<div id="counts">loading...</div>
<small>Each photo is saved on the Jetson at full camera resolution (this preview is smaller).</small>
<script>
  function show(d) { document.getElementById('msg').textContent = d.message;
                     document.getElementById('counts').textContent = d.counts; }
  function act(path) {
    fetch(path, { method: 'POST', headers: { 'X-Capture': '1' } })
      .then(function (r) { return r.json(); }).then(show)
      .catch(function () { document.getElementById('msg').textContent = 'Lost connection to the Jetson'; });
  }
  fetch('/status').then(function (r) { return r.json(); }).then(show);
  document.addEventListener('keydown', function (e) {
    if (e.repeat || e.ctrlKey || e.metaKey || e.altKey) return;
    var k = e.key.toLowerCase();
    if (k === 'm') act('/save?label=metal');
    else if (k === 'p') act('/save?label=plastic');
    else if (k === 'n') act('/save?label=neither');
    else if (k === 'u') act('/undo');
  });
</script></body></html>
"""


def csi_pipeline(width=1280, height=720, fps=30):
    return ("nvarguscamerasrc ! video/x-raw(memory:NVMM), width=%d, height=%d, framerate=%d/1 ! "
            "nvvidconv ! video/x-raw, format=BGRx ! videoconvert ! video/x-raw, format=BGR ! appsink"
            % (width, height, fps))


class LatestFrame(object):
    """Reads the camera continuously in a background thread so a save always uses the CURRENT frame
    (otherwise OpenCV hands back stale frames from its internal buffer)."""

    def __init__(self, cap):
        self.cap = cap
        self.frame = None
        self.lock = threading.Lock()
        self.running = True
        self.thread = threading.Thread(target=self._loop)
        self.thread.daemon = True
        self.thread.start()

    def _loop(self):
        while self.running:
            ok, frame = self.cap.read()
            if ok:
                with self.lock:
                    self.frame = frame
            else:
                time.sleep(0.05)

    def get(self):
        with self.lock:
            return None if self.frame is None else self.frame.copy()

    def stop(self):
        self.running = False
        self.thread.join(timeout=1.0)


class Saver(object):
    """Saves frames into out_dir/<label>/ and supports undo. Used by both the terminal and the web page."""

    def __init__(self, out_dir, grabber):
        self.out_dir = out_dir
        self.grabber = grabber
        self.lock = threading.Lock()
        self.history = []
        for name in LABELS.values():
            os.makedirs(os.path.join(out_dir, name), exist_ok=True)

    def counts_text(self):
        parts = []
        for name in LABELS.values():
            d = os.path.join(self.out_dir, name)
            n = len([f for f in os.listdir(d) if f.lower().endswith(".jpg")])
            parts.append("%s %d" % (name, n))
        return " | ".join(parts)

    def save(self, label):
        with self.lock:
            frame = self.grabber.get()
            if frame is None:
                return False, "No camera frame yet"
            stem = "%s_%s_%03d" % (label, time.strftime("%Y%m%d_%H%M%S"), int((time.time() % 1) * 1000))
            name = stem + ".jpg"
            suffix = 0
            while os.path.exists(os.path.join(self.out_dir, label, name)):   # never overwrite a photo
                suffix += 1
                name = "%s_%d.jpg" % (stem, suffix)
            path = os.path.join(self.out_dir, label, name)
            if not cv2.imwrite(path, frame, [cv2.IMWRITE_JPEG_QUALITY, 95]):
                return False, "ERROR: could not write " + path
            self.history.append(path)
            return True, "saved %s -> %s" % (label, name)

    def undo(self):
        with self.lock:
            if self.history:
                path = self.history.pop()
                if os.path.exists(path):
                    os.remove(path)
                    return True, "deleted " + os.path.basename(path)
            return False, "nothing to undo"


class ThreadedServer(socketserver.ThreadingMixIn, HTTPServer):
    daemon_threads = True
    allow_reuse_address = True


def make_handler(saver, grabber, preview_width):
    class Handler(BaseHTTPRequestHandler):
        def log_message(self, *args):       # keep the terminal clean
            pass

        def _allowed_host(self):
            # Only answer requests addressed to localhost (blocks DNS-rebinding tricks)
            return self.headers.get("Host", "").split(":")[0] in ("localhost", "127.0.0.1")

        def _reply(self, code, body, ctype):
            self.send_response(code)
            self.send_header("Content-Type", ctype)
            self.send_header("Content-Length", str(len(body)))
            self.send_header("Cache-Control", "no-store")
            self.end_headers()
            self.wfile.write(body)

        def _json(self, ok, message, code=200):
            body = json.dumps({"ok": ok, "message": message, "counts": saver.counts_text()}).encode()
            self._reply(code, body, "application/json")

        def do_GET(self):
            if not self._allowed_host():
                return self._reply(403, b"forbidden", "text/plain")
            path = urlparse(self.path).path
            if path == "/":
                self._reply(200, PAGE.encode("utf-8"), "text/html; charset=utf-8")
            elif path == "/status":
                self._json(True, "ready")
            elif path == "/stream":
                self._stream()
            else:
                self._reply(404, b"not found", "text/plain")

        def do_POST(self):
            # The custom header means other websites in your browser can't trigger a save
            if not self._allowed_host() or self.headers.get("X-Capture") != "1":
                return self._reply(403, b"forbidden", "text/plain")
            url = urlparse(self.path)
            if url.path == "/save":
                label = parse_qs(url.query).get("label", [""])[0]
                if label not in LABELS.values():
                    return self._json(False, "unknown label", 400)
                ok, msg = saver.save(label)
                self._json(ok, msg)
            elif url.path == "/undo":
                ok, msg = saver.undo()
                self._json(ok, msg)
            else:
                self._reply(404, b"not found", "text/plain")

        def _stream(self):
            self.send_response(200)
            self.send_header("Content-Type", "multipart/x-mixed-replace; boundary=frame")
            self.send_header("Cache-Control", "no-store")
            self.end_headers()
            try:
                while True:
                    frame = grabber.get()
                    if frame is not None:
                        h, w = frame.shape[:2]
                        if w > preview_width:
                            frame = cv2.resize(frame, (preview_width, int(h * preview_width / w)))
                        ok, jpg = cv2.imencode(".jpg", frame, [cv2.IMWRITE_JPEG_QUALITY, 70])
                        if ok:
                            data = jpg.tobytes()
                            self.wfile.write(b"--frame\r\nContent-Type: image/jpeg\r\nContent-Length: "
                                             + str(len(data)).encode() + b"\r\n\r\n" + data + b"\r\n")
                    time.sleep(0.1)          # about 10 preview frames per second
            except (OSError, ValueError):    # browser tab closed
                pass

    return Handler


def read_key(use_raw):
    """Return one key (lowercase) or "" if nothing was pressed in 0.2 s. Returns "q" on end of input."""
    if use_raw:
        ready, _, _ = select.select([sys.stdin], [], [], 0.2)
        if not ready:
            return ""
        ch = sys.stdin.read(1)
        return ch.lower() if ch else "q"
    line = sys.stdin.readline()          # fallback when not a real terminal: type a letter + Enter
    if line == "":
        return "q"
    return line.strip().lower()[:1]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--camera", choices=["usb", "csi"], default="usb")
    ap.add_argument("--cam-index", type=int, default=0, help="USB camera number (/dev/video0 = 0)")
    ap.add_argument("--out", default=os.path.expanduser("~/work/captures"))
    ap.add_argument("--width", type=int, default=0, help="optional USB capture width, e.g. 1280")
    ap.add_argument("--height", type=int, default=0, help="optional USB capture height, e.g. 720")
    ap.add_argument("--web", action="store_true", help="also serve a live preview page in your browser")
    ap.add_argument("--port", type=int, default=8080, help="port for --web (default 8080)")
    ap.add_argument("--preview-width", type=int, default=640, help="width of the browser preview in pixels")
    args = ap.parse_args()

    if args.camera == "usb":
        cap = cv2.VideoCapture(args.cam_index)
        if args.width and args.height:
            cap.set(cv2.CAP_PROP_FRAME_WIDTH, args.width)
            cap.set(cv2.CAP_PROP_FRAME_HEIGHT, args.height)
    else:
        cap = cv2.VideoCapture(csi_pipeline(), cv2.CAP_GSTREAMER)
    if not cap.isOpened():
        raise SystemExit("Could not open the camera. Check the cable and --cam-index (run: ls /dev/video*).")

    grabber = LatestFrame(cap)
    t0 = time.time()
    while grabber.get() is None:
        if time.time() - t0 > 8:
            grabber.stop()
            cap.release()
            raise SystemExit("Camera opened but no frames arrived within 8 seconds.")
        time.sleep(0.1)

    saver = Saver(args.out, grabber)
    server = None
    if args.web:
        try:
            # 127.0.0.1 = reachable only from the Jetson itself (use the SSH tunnel from your laptop)
            server = ThreadedServer(("127.0.0.1", args.port), make_handler(saver, grabber, args.preview_width))
        except OSError as e:
            grabber.stop()
            cap.release()
            raise SystemExit("Could not start the web page on port %d (%s). Is another program using it? "
                             "Try --port 8081." % (args.port, e))
        threading.Thread(target=server.serve_forever, daemon=True).start()
        print("Web page running on the Jetson at port %d." % args.port)
        print("On your laptop, in a new PowerShell window:  ssh -L %d:localhost:%d YOURUSER@YOURJETSON"
              % (args.port, args.port))
        print("Then open  http://localhost:%d  in your browser." % args.port)

    use_raw = sys.stdin.isatty()
    old_settings = None
    if use_raw:
        import termios
        import tty
        old_settings = termios.tcgetattr(sys.stdin)
        tty.setcbreak(sys.stdin.fileno())      # single keypress, Ctrl+C still works

    print("Saving to:", args.out)
    if use_raw or not args.web:
        print("Keys: m = metal | p = plastic | n = neither | u = undo last | q = quit"
              + ("" if use_raw else "   (not a terminal: type the letter then press Enter)"))
    else:
        print("Not a terminal, so use the browser page. Press Ctrl+C here to stop.")
    print("Current:", saver.counts_text())

    try:
        while True:
            if not use_raw and args.web:         # no terminal input to read: just keep serving the page
                time.sleep(0.5)
                continue
            key = read_key(use_raw)
            if key == "":
                continue
            if key == "q":
                break
            if key in LABELS:
                ok, msg = saver.save(LABELS[key])
                print(msg, "  [%s]" % saver.counts_text())
            elif key == "u":
                ok, msg = saver.undo()
                print(msg, "  [%s]" % saver.counts_text())
            else:
                print("unknown key '%s' (use m, p, n, u, q)" % key)
    except KeyboardInterrupt:
        pass
    finally:
        if old_settings is not None:
            import termios
            termios.tcsetattr(sys.stdin, termios.TCSADRAIN, old_settings)
        if server is not None:
            server.shutdown()
        grabber.stop()
        cap.release()
    print("Done.", saver.counts_text())


if __name__ == "__main__":
    main()
