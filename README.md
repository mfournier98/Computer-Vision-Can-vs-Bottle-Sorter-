# Computer Vision Can vs. Bottle Sorter

AI-Powered Recycling Sorter: An automated recycling system that uses computer vision and edge AI to identify metal cans and plastic bottles in real time and sort them into their respective collection bins using a servo-actuated mechanism.

<p align="center">
  <img width="420" height="340" alt="GIF 1 (1)" src="https://github.com/user-attachments/assets/d8191e20-bd9d-49f7-824f-c13773150371" />
</p>


## Credit Line & Team
Developed by Maeve MacAuley, Matthew Fournier, and Darrian Michalides as the final project for
ME/EE 5990: Edge AI and Robotics, University of Vermont, Fall 2026.
Instructor: Dr. Alireza Fath.

| Team Member | Role | Contributions |
| --- | --- | --- |
| Maeve MacAuley | Mechanical Lead | Hardware integration and model training |
| Matthew Fournier | System Lead | Mechanical design and model creation |
| Darrian Michalides | Model Lead | Model creation and model training |

## Table of Contents

- [Overview & Motivation](#overview--motivation)
- [Demo](#demo)
- [System Architecture](#system-architecture)
- [Hardware](#hardware)
- [Software & Libraries](#software--libraries)
- [Installation](#installation)
- [Usage / How to Run](#usage--how-to-run)
- [Technical Approach](#technical-approach)
- [Results & Evaluation](#results--evaluation)
- [Limitations, Ethics & Future Work](#limitations-ethics--future-work)
- [Repository Structure](#repository-structure)
- [Acknowledgments & References](#acknowledgments--references)
- [AI-Use Disclosure](#ai-use-disclosure)
- [License](#license)

## Overview & Motivation

Our project addresses the recycling industry's need for better sorting, which produces cleaner recycling. Plastic waste is a growing global problem, and only a small fraction of it is actually recycled [[1]](#ref1). Recycling facilities use some automated mechanical systems to sort material, but they also rely on workers who stand beside the line and pick out specific materials by eye. These workers have to reach in, grab the right items, and manually sort them or remove contaminants. The job is difficult to fill and unpleasant to work.

With edge AI, a camera can replace the worker's eyes and mechanical arms can replace their hands. This produces higher-quality recycling that benefits the environment and frees up human labor for other tasks. It can also lower the cost of recycling and make recycling processes more widely available.

This idea has already been explored in both research and industry. In 2016, the TrashNet dataset of 2,527 single-item images reached about 63% accuracy using early machine learning methods [[3]](#ref3). By 2021, an optimized CNN using transfer learning and image augmentation reached 99.6% on the same dataset [[4]](#ref4). In industry, AMP Robotics uses AI vision to guide robot arms on conveyors at about 80 picks per minute with up to 99% accuracy, but on costly facility-grade hardware [[2]](#ref2). What is left open is that these benchmarks use clean single-item photos, while real recycling streams are crushed and mixed, and industrial systems are expensive. Our project aims for a compact, low-cost sorter that brings vision and robotics together on a single edge device.

The key features of this project are a high-mounted camera that feeds images to a neural network running on a Jetson, and a servo-actuated mechanical arm at the base of the ramp that sorts the materials.

This project draws on several course modules, particularly **Module 2: Vision Deep Neural Networks** and **Module 4: Autonomous Robotics**. It relies on a neural network our team created and trained on bottles and cans, using the same transfer learning and augmentation approach that worked well in prior work [[4]](#ref4). A product used by recycling plants would rely on a similar but more robust system that can target whichever materials the plant needs. Our system uses a simple servo as a proof of concept for sorting. A product deployed at recycling plants would use an autonomous robotic arm that can grab or redirect specific materials, like the AMP Cortex system [[2]](#ref2).

## Demo
<p align="center">
  <img width="420" height="340" alt="GIF 2 (1)" src="https://github.com/user-attachments/assets/10dd941b-684e-4128-be64-82c17bd7447c" />
  <img width="420" height="340" alt="GIF 4" src="https://github.com/user-attachments/assets/2b88e40f-e0c0-4d15-830a-b3f801c7c2d1" />

</p>


Link to full demo video with project explanation:
```
https://drive.google.com/file/d/1Z0MDnS_8vyau_BDHRUOL6N-i74xU6LeT/view?usp=sharing
```


## System Architecture
<p align="center">
  <img width="541" height="842" alt="image" src="https://github.com/user-attachments/assets/2fdc5072-7143-446d-a8cf-9c937dfc5cbb" />
</p>
<p align="center">Figure 1: Flowchart of system architecture.</p>

## Hardware - MM
The recycling sorter uses an NVIDIA Jetson Orin Nano for image classification and servo control. A USB webcam mounted above the sorting platform captures images of incoming recyclables. A single servo beneath the platform rotates a 3D-printed arm to direct aluminum cans and plastic bottles into separate collection areas. The inclined platform uses gravity to move items through the sorting system.
### Bill of Materials
| Component | Quantity | Purpose | Design Files |
| --- | ---: | --- | --- |
| NVIDIA Jetson Orin Nano Developer Kit | 1 | Runs the vision model and controls the servo | — |
| Jetson power supply | 1 | Powers the Jetson independently of the servo | — |
| Logitech USB webcam | 1 | Captures images of the sorting platform | — |
| SG90 micro servo motor | 1 | Rotates the sorting arm between three positions | — |
| L298N motor driver module | 1 | Provides the 5 V supply connection | — |
| Battery pack | 1 | Supplies the external servo power circuit | — |
| Breadboard | 1 | Provides shared ground and wiring connections | — |
| Jumper wires | As needed | Connect the Jetson, servo, and power circuit | — |
| Laser-cut wood base | 1 | Support recycling items | [Drawing](hardware/ME5990%20BasePlate.dwg) |
| Laser-cut sidewalls | 2 | Contains recycling items | [Drawing](hardware/ME5990_Walls.dwg) |
| 12.5"x 4"x 1/8" wood piece supporting camera | 1 | Provides additional height to camera | — |
| 3D-printed PLA sorting arm | 1 | Directs objects into the appropriate collection area | [SolidWorks](hardware/bar.SLDPRT), [STL](hardware/bar.STL) |
| 3D-printed PLA servo mounting bracket | 1 | Secures the servo beneath the platform | [SolidWorks](hardware/servo%20bracket.SLDPRT), [STL](hardware/servo%20bracket.STL) |
| 3D-printed PLA camera mounting stand | 1 | Secures the overhead camera mount above the platform | [SolidWorks](hardware/camera%20stand.SLDPRT), [STL](hardware/camera%20stand.STL) |
| 3D-printed PLA assembly bracket pieces | 6 | Attached wood base and side walls | [SolidWorks](hardware/bracket.SLDPRT), [STL](hardware/bracket.STL) |
| 3D-printed support long leg | 2 | Hold the platform at an incline | [SolidWorks](hardware/long%20leg.SLDPRT), [STL](hardware/long%20leg.STL) |
| 3D-printed support short leg | 2 | Hold the platform at an incline | [SolidWorks](hardware/short%20leg.SLDPRT), [STL](hardware/short%20leg.STL) |
| 9.5" lead screw | 1 | Supports the laser-cut overhead camera mount | — |
| Washer | 1 | Attaches the lead screw to the camera mount | — |
| Small mounting screws | 1 | Secure the servo to bracket | — |
| Hot glue | As needed | Secure the servo and assembly | — |
| Painter's tape | As needed | Secure the servo and assembly | — |

All available mechanical design files can be found in the [hardware directory](hardware/). Original SolidWorks part files are provided to allow users to modify the design, while STL files are provided for direct use in 3D-printing slicer software.

### Mechanical Assembly
The base, sidewalls and overhead camera mount were designed in SolidWorks and laser-cut from wood. The sidewalls constrain the objects to the camera's field of view and guide them toward the sorting arm. The arm and servo bracket were 3D-printed from PLA. The servo is mounted under the base, with its output shaft passing through the platform and connecting to the arm. The arm rotates 45° in either direction from its neutral position, opening one path while blocking the other.
<table align="center">
  <tr>
    <td align="center">
      <img width="350" alt="cad overhead" src="https://github.com/user-attachments/assets/39c56795-1722-4463-aff5-4cc8e0ee3833" />
    </td>
    <td align="center">
      <img width="350" alt="cad under" src="https://github.com/user-attachments/assets/53e77140-524b-4c8e-9a6c-f3a063df4322" />
    </td>
  </tr>
  <tr>
    <td align="center">(a) Labeled overhead view</td>
    <td align="center">(b) Underside view</td>
  </tr>
</table>
<p align="center">
  Figure 2: SolidWorks assembly of the system showing (a) the camera mount, 
  base, sidewalls, and actuated arm, and (b) the servo mounting location 
  on the underside of the platform.
</p>

<table align="center">
  <tr>
    <td align="center">
      <img width="300" alt="front_view" src="https://github.com/user-attachments/assets/4c193596-5a14-476a-819d-48836329af0b" />
    </td>
    <td align="center">
      <img width="300" alt="side_view" src="https://github.com/user-attachments/assets/ea08fe0b-8f86-4ac6-9796-d814117e949f" />
    </td>
  </tr>
  <tr>
    <td align="center">(a) Front view</td>
    <td align="center">(b) Side view</td>
  </tr>
</table>
<p align="center">
  Figure 3: Front and side views of the fully assembled system.
</p>

Figure 3a and 3b show the full system built with all of the required components to be referenced when building and assembling the system. The mechanical design files of required components are available in the [hardware directory](hardware/), including the SolidWorks files, STL files for the arm, bracket and legs, and laser-cutting files for the wooden components.

### Wiring & Servo Control
The following connections were used in to create this system. The servo signal uses physical header pin 32 (GPIO.BOARD numbering), and the Jetson and external servo supply share a common ground.

| From | To |
| --- | --- |
| Servo red wire | L298N 5 V terminal (verify configured as regulated output) |
| Servo brown wire | Common ground |
| Servo yellow wire | Jetson physical pin 32 (PWM signal) |
| Jetson physical pin 6 | Common ground |
| Battery pack positive | L298N motor-supply terminal labeled 12 V |
| Battery pack negative | L298N GND and common ground |
| USB webcam | Jetson USB port |

<p align="center">
<img width="745" height="470" alt="wiring" src="https://github.com/user-attachments/assets/2823c12d-5c00-4ef4-8a85-dafa661f977c" />
<p align="center">Figure 4: Close-up image of wiring connections.</p>
</p>
Safety Note: Disconnect both power supplies before changing wiring. Do not connect the external 5 V supply to the Jetson's GPIO or power pins. Verify the servo accepts the Jetson's 3.3 V PWM signal, and configure pin 32 for hardware PWM. Keep hands clear of the arm during operation.
*Bill of materials (Jetson Orin Nano kit parts plus any additional hardware), photos of the robot or setup, wiring notes, and CAD/3D-print files or links.*

## Software & Libraries - DM

*A table of every library or framework used, with version and purpose. Include JetPack, OS, Python, and ROS 2 distribution versions.*

The model is **trained in Google Colab** and **runs on the Jetson**. The two environments are listed separately: you only need the Jetson libraries to run the sorter.

### On the Jetson (required to run the system)

| Library / Framework | Version | Purpose |
| --- | --- | --- |
| JetPack | 7.2.1 | NVIDIA Jetson software environment |
| Jetson Linux (L4T) | 39.2.1 | System drivers and board support |
| OS | Ubuntu 24.04 LTS | Operating system |
| Python | 3.12.3 | Programming language |
| CUDA | 13.2 | GPU acceleration |
| PyTorch | 2.14.1+cu130 | Neural network inference |
| torchvision | 0.29.2+cu132 | ResNet-18 architecture |
| OpenCV | 4.15.0-dev | Camera capture and image processing |
| NumPy | 1.26.4 | Numerical and image array operations |
| Jetson.GPIO | 2.1.13 | Servo control through hardware PWM |
| IPython | 9.17.1 | Live image and notebook output |
| JupyterLab | 4.6.3 | Interactive notebook interface |
| ipykernel | 7.3.0 | Jupyter Python execution environment |

### In Google Colab (used only to train the model)

| Library / Framework | Version | Purpose |
| --- | --- | --- |
| Python | 3.13.16 | Colab runtime (T4 GPU) |
| PyTorch | 2.14.1 (CUDA 13.0) | Building, training, and saving the neural network (`torch.nn`, `DataLoader`) |
| torchvision | 0.29.1 (CUDA 13.0) | Pretrained model backbone (`models`), image loading (`datasets.ImageFolder`), and data augmentation (`transforms`) |
| scikit-learn | 1.6.1 | Train/validation split (`train_test_split`) and evaluation (`classification_report`, `confusion_matrix`) |
| NumPy | 2.4.6 | Array handling and random seeding |
| Matplotlib | 3.10.0 | Training curves and confusion-matrix plots |
| Python standard library | — | `os`, `shutil`, `subprocess`, `json`, `random`: file handling, unzipping the dataset, saving class labels |

## Installation - MM
*Step-by-step, copy-paste commands in code blocks, from a fresh Jetson to a ready environment. Include how to obtain model weights and datasets.*
The initial Jetson configuration followed NVIDIA's official Jetson Orin Nano Quick Start Guide [3] and the ME/EE 5990 course deployment guide [1]. The Python virtual environment and headless JupyterLab configuration were adapted from the course-provided Headless Lab Setup Guide [2].

### 1. Set Up the NVIDIA Jetson Orin Nano

Follow the official [NVIDIA Jetson Orin Nano Quick Start Guide](https://docs.nvidia.com/jetson/orin-nano-devkit/user-guide/latest/quick_start.html) to complete the initial setup of the Jetson.

The recycling sorter was developed and tested using the following system environment:

| Component | Version |
| --- | --- |
| JetPack | 7.2.1-b49 |
| Jetson Linux (L4T) | 39.2.1 |
| Operating System | Ubuntu 24.04.5 LTS |
| Python | 3.12.3 |
| CUDA Toolkit | 13.2.86 |

After completing the initial Ubuntu setup, connect the Jetson to the internet and install the full JetPack package:

```bash
sudo apt update
sudo apt install nvidia-jetpack
sudo reboot
```

For reproducibility, use the same JetPack release as the original system. Previous releases are available through the [NVIDIA JetPack Archive](https://developer.nvidia.com/embedded/jetpack-archive).

### 2. Configure the Python Environment

Create and activate a Python virtual environment named `edgeai`:

```bash
sudo apt install -y python3-venv python3-pip python3-opencv v4l-utils

python3 -m venv --system-site-packages ~/edgeai
source ~/edgeai/bin/activate

python -m pip install --upgrade pip setuptools wheel
```

From the root of the downloaded repository, install the required Python dependencies:

```bash
python -m pip install -r requirements.txt
```

Install the versions of PyTorch and torchvision used during project development:

```bash
python -m pip install "torch==2.14.1+cu130" "torchvision==0.29.2+cu132" \
    --extra-index-url https://download.pytorch.org/whl/cu130 \
    --extra-index-url https://download.pytorch.org/whl/cu132
```

The project was developed using OpenCV 4.15.0-dev, built from source as part of the ME/EE 5990 course environment.

Register the virtual environment as a Jupyter kernel:

```bash
python -m ipykernel install --user --name=edgeai --display-name="Recycling Sorter"
```

Verify the installation and GPU availability:

```bash
python -c "import torch, torchvision, cv2; print('CUDA available:', torch.cuda.is_available())"
```

The expected output is:

```text
CUDA available: True
```

### 3. Configure the Camera and Servo Motor

Connect the Logitech C270 USB webcam and wire the servo motor according to the wiring instructions in the Hardware section.

Verify that the USB camera is recognized:

```bash
v4l2-ctl --list-devices
```

The notebook uses `/dev/video0` by default.

The servo is controlled through physical pin 32 of the Jetson's GPIO header using a 50 Hz PWM signal. Ensure that pin 32 is configured for hardware PWM.

During development, the PWM7 clock required additional configuration for the servo to operate correctly. Create the following configuration script on the Jetson:

```bash
sudo tee /usr/local/sbin/configure-servo-pwm.sh > /dev/null <<'EOF'
#!/bin/bash
set -e

BASE=/sys/kernel/debug/bpmp/debug/clk/pwm7

# Wait for the clock interface to become available
for i in {1..30}; do
    if [ -e "$BASE/state" ] && [ -e "$BASE/rate" ]; then
        break
    fi
    sleep 1
done

# Enable PWM7 and request the working clock rate
echo 1 > "$BASE/state"
echo 19200000 > "$BASE/rate"

echo "PWM7 clock configured."
cat /sys/kernel/debug/clk/pwm7/clk_rate
EOF
```

Make the script executable and run it:

```bash
sudo chmod +x /usr/local/sbin/configure-servo-pwm.sh
sudo /usr/local/sbin/configure-servo-pwm.sh
```

This enables the PWM7 clock and requests a clock rate of 19.2 MHz. The configuration may need to be reapplied after rebooting. This workaround is specific to the Jetson configuration used in this project.

### 4. Download the Project Files and Trained Model

Download this repository by selecting **Code → Download ZIP** at the top of the GitHub page.

The following files are required to operate the recycling sorter:

- [recycling_sorter.ipynb](code/recycling_sorter.ipynb) — Main sorting notebook.
- [meta.json](code/meta.json) — Model configuration and class labels.
- [model_best.pt](../../releases/download/v1.0/model_best.pt) — Trained ResNet-18 model weights, provided as a GitHub Release asset due to file size.

Create a working directory on the Jetson:

```bash
mkdir -p ~/work
```

Place all three files in this directory. The provided model weights allow the system to operate without additional model training.

### 5. Obtain the Dataset (Optional)

The images collected during project development are available in [captures.zip](code/captures.zip).

Download and extract the ZIP file to access the images. Additional images can be collected using the provided [capture.py](code/capture.py) script.

The captured images are not required to operate the recycling sorter using the provided trained model.
### 6. Launch JupyterLab

Activate the virtual environment and launch JupyterLab:

```bash
source ~/ME5990/edgeai/bin/activate
jupyter lab
```

If the Jetson has already been configured for headless operation using the course setup guide, JupyterLab can instead be started using:

```bash
sudo systemctl start jupyterlab
```

Connect a laptop to the configured Jetson hotspot and open `http://192.168.50.1:8888` in a web browser. Keep authentication enabled when accessing JupyterLab over a network.

Navigate to `code/recycling_sorter.ipynb` and select the **ME5990 Edge AI** kernel.

The system is now ready for calibration and operation. Follow the instructions in the Usage / How to Run section. For initial testing, set `SERVO_MODE = "none"` in Section 2 to test the classification system without physically actuating the servo.

### Troubleshooting

| Issue | Possible Solution |
| --- | --- |
| Camera does not open | Verify the USB connection and camera index, and close other notebooks using the camera. |
| Model files not found | Verify the locations of `model_best.pt` and `meta.json` and update the `WORK` variable. |
| Servo does not move | Check wiring, GPIO permissions, pin configuration, and the PWM7 clock configuration. |
| CUDA is unavailable | Verify that PyTorch and torchvision are compatible with the installed JetPack and CUDA versions. |
| JupyterLab does not start | Verify that the virtual environment is activated or check the status of the JupyterLab service. |

## Usage / How to Run

### Launch Instructions

1. Power on the NVIDIA Jetson Orin Nano and connect the USB camera and servo motor.
2. Open a terminal and launch Jupyterlab:

   ```bash
   sudo systemctl start jupyterlab
   ```

3. Open `recycling_sorter_exit_hold_v2.ipynb`.
4. Run the notebook cells in order to initialize the hardware, load the trained AI model, and calibrate the sorting ramp.
5. Ensure the sorting ramp is empty during calibration.
6. Run the continuous sorting cell to begin operation.

### Expected Output

The system displays a live camera feed and monitors the sorting ramp for incoming recyclable objects. When an object is detected, the trained AI model generates a classification and confidence score. If the confidence score exceeds the predetermined threshold, the servo moves to the corresponding sorting position.

| Classification | Servo Angle | Action |
|---|---:|---|
| Metal | 45° | Directs object into the metal bin |
| Plastic | 135° | Directs object into the plastic bin |
| Empty | 90° | Returns to the neutral position |

The system continuously repeats this process while displaying classification results and system status.

**System Demonstration:**
<p align="center">
<img width="420" height="340" alt="GIF 3" src="https://github.com/user-attachments/assets/a26f5f34-e70c-4f4c-88a9-9149957357fb" />
</p>

### Safe Shutdown

1. Stop placing objects into the sorting system.
2. Allow the current sorting cycle to finish.
3. Select **Kernel → Interrupt Kernel** in Jupyterlab or type ii to end the kernal.
4. Verify that the servo returns to its neutral position of 90°.
5. Run the camera cleanup cell to release the camera.
6. Shut down the Jetson using the following terminal command:

   ```bash
   sudo shutdown -h now
   ```


## Technical Approach - DM
   
   *Your report: model choice, dataset (source, size, labeling, splits), training procedure, edge deployment and optimization (e.g., TensorRT, FP16), control or navigation logic, key design decisions and alternatives you tried.*

### Model
Instead of building a neural network from scratch, we started with ResNet-18, a well-known convolutional neural network (CNN) that has already been trained on millions of everyday images. A CNN is the standard type of network for image recognition: it learns to pick out simple features like edges and shine first, then combines them into shapes and whole objects. We retrained ResNet-18's final layer so it only has to answer one question: is this a metal can or a plastic bottle? This works much better with a small dataset like ours, and the model is small enough to run on the Jetson Nano. Since our ramp only delivers one item at a time to the same spot, the model just has to identify the item, not find it in the image.

### Dataset
Our dataset has 146 photos, 73 of cans and 73 of bottles. Most were taken with our own camera on the actual sorting setup, using about 15 cans and 15 bottles placed in different positions and in different forms (crushed, not crushed, etc). We added a few photos from online for variety. To get more out of our photos, every image is randomly changed each time the model sees it: cropped, flipped, rotated, brightened or darkened, blurred, or partly covered. Over 15 rounds of training, this turned our 146 photos into about **2,190 different training images**. We tested the model on a separate set of 9 photos it had never seen: cans, bottles, and random objects that are neither. This proved a perfect success rate.

### Training
We trained the model in Google Colab using a free GPU. Training took 15 rounds (epochs) and only a few minutes. Once it was done, we saved the model file and copied it onto the Jetson.

### Running on the Jetson
The whole system runs on the Jetson, with no internet or cloud connection needed. The Jetson is constantly taking pictures and running each one through the CNN, since the model runs faster than the frame rate of the camera. Once a frame gives at least **60% confidence**, the Jetson turns the servo arm one way for metal and the other way for plastic. This is often fast enough that the decision is made before the can or bottle even reaches the arm. If no frame reaches 60% confidence, the item is treated as "neither." The arm doesn't move, the item stops at the bottom of the ramp, and a person removes it by hand.

### Key design decisions
- **Using a confidence cutoff for "neither"** instead of training a third category. The system can reject unfamiliar objects without us needing photos of every possible piece of trash.
- **Taking training photos on the real setup** so the model learns the same camera angle, lighting, and background it sees when sorting.
- **Randomly changing photos during training** to make up for having only about 20 physical objects to photograph.
   

## Results & Evaluation
### Overall System Performance

The final recycling sorting system successfully achieved the primary objectives established in Milestone 1. The team developed a robotic sorting system capable of identifying aluminum cans and plastic bottles using computer vision and automatically directing each object into its appropriate recycling channel using a servo-actuated arm. The trained ResNet-18 model was successfully deployed on the NVIDIA Jetson Orin Nano and integrated with the camera and mechanical sorting assembly to create an autonomous recycling sorting system.

During physical testing, the system demonstrated the ability to repeatedly identify and sort recyclable objects without manual intervention. Once an object enters the camera's field of view, the model generates a classification and corresponding confidence score. When the confidence score exceeds the established threshold, the servo actuates the arm 45 degrees from its center position in the appropriate direction. Once the object has cleared the sorting area, the arm returns to its neutral position, allowing the system to receive another object.

### Model Accuracy and Generalization

One of the most significant results of the final project was the model's ability to correctly classify plastic bottles that were not included in its training dataset. During testing, the team introduced previously unseen bottles into the sorting system, and the model was still able to correctly identify and sort them. This demonstrated that the model was capable of generalizing beyond its training dataset rather than simply memorizing the specific objects used during training. This capability is particularly important for recycling applications because recyclable objects can vary significantly in size, shape, color, branding, and packaging. A successful recycling sorting system must be capable of identifying categories of recyclable materials rather than individual products. During Milestone 2, the preliminary model correctly predicted of 87.5% recycling. 


**Table 1: Classification results.**

| Trial | Actual Material | Predicted Material | Confidence | Inference Time |
|---:|---|---|---:|---:|
| 1 | Metal | Metal | 80% | 29 ms |
| 2 | Metal | Metal | 81% | 24 ms |
| 3 | Plastic | Plastic | 86% | 28 ms |
| 4 | Metal | Metal | 98% | 28 ms |
| 5 | Plastic | Plastic | 90% | 28 ms |
| 6 | Plastic | Plastic | 83% | 28 ms |
| 7 | Metal | Metal | 98% | 27 ms |
| 8 | Plastic | Plastic | 88% | 29 ms |
| 9 | Metal | Metal | 82% | 28 ms |
| 10 | Plastic | Plastic | 85% | 27 ms |
| 11 | Metal | Metal | 94% | 28 ms |
| 12 | Plastic | Plastic | 89% | 29 ms |
| 13 | Metal | Metal | 87% | 26 ms |
| 14 | Plastic | Plastic | 92% | 28 ms |
| 15 | Metal | Metal | 93% | 28 ms |
| 16 | Plastic | Plastic | 83% | 27 ms |
| 17 | Metal | Metal | 96% | 29 ms |
| 18 | Plastic | Plastic | 81% | 28 ms |
| 19 | Metal | Metal | 89% | 27 ms |
| **Combined Average** | — | — | **88.2%** | **27.7 ms** |

During the trials, the system correctly classified every object, resulting in a classification accuracy of 100% for the experimental sample. The measured confidence scores ranged from 80% to 98%, with an average confidence of 88.2%. The testing results indicate that the model was effective at distinguishing between aluminum cans and plastic bottles under the operating conditions of the robot. However, further experimental testing with a larger variety of recyclable objects would be necessary to establish a better overall classification accuracy, precision, and recall of the final model.

### Inference Speed and System Responsiveness

Another important result of the project was the speed at which the AI model was able to process images and make classification decisions on the NVIDIA Jetson Orin Nano. Initial benchmark testing produced an average inference time of approximately 26 milliseconds per image. During physical testing, the model achieved an average inference time of 27.7 milliseconds, with individual inference times ranging from 24 to 29 milliseconds. This corresponds to an equivalent computational processing rate of approximately 36.1 images per second, demonstrating that the model is capable of performing real-time image classification.

The camera's frame rate was sufficient to provide the AI model with a continuous stream of updated images, allowing the system to quickly identify incoming recyclable objects. The model continuously processes the most recent camera frame and generates a classification and confidence score. Once the confidence score exceeds the established threshold, the servo is immediately commanded to move to the appropriate sorting position. The combination of continuous image acquisition and low inference latency allows the system to respond quickly to incoming objects, making the mechanical sorting process the primary limitation on overall system throughput rather than the AI model or camera.

**Table 2: Measured AI model performance and system configuration.**

| Performance Metric | Result |
|---|---:|
| Initial benchmark inference time | 26 ms |
| Initial equivalent inference rate | 38.5 images/s |
| Average live inference time | 27.7 ms |
| Minimum sampled inference time | 24 ms |
| Maximum sampled inference time | 29 ms |
| Equivalent live inference rate | 36.1 images/s |
| Average measured classification confidence | 88.2% |
| Minimum sampled classification confidence | 80% |
| Maximum sampled classification confidence | 98% |
| Metal minimum servo hold time | 1.0 s |
| Plastic minimum servo hold time | 2.5 s |
| Servo neutral position | 90° |
| Servo actuation angle from center | ±45° |
| Recorded correct classifications | 19/19 |
| Recorded classification accuracy | 100% |

The inference time of the AI model was significantly shorter than the time required for the mechanical sorting process. As a result, the overall sorting speed was primarily limited by the physical movement of the recyclable objects and the servo control sequence rather than the computational performance of the AI model. The equivalent inference rate represents the computational processing capability of the model rather than the measured camera frame rate or physical sorting throughput.

### Mechanical Sorting Reliability

During the development and testing of the integrated system, the team identified several challenges associated with the mechanical sorting process. In particular, plastic bottles required more time to completely clear the sorting area than aluminum cans. Returning the servo to its neutral position too early could interfere with the movement of a bottle and potentially cause it to become stuck within the sorting mechanism.

To address this issue, the team implemented material-specific servo hold times. The servo was programmed to remain in its sorting position for a minimum of 1.0 second for aluminum cans and 2.5 seconds for plastic bottles. This provided sufficient additional time for plastic bottles to travel down their respective sorting channels.

The team also implemented camera-based detection to determine whether the sorting ramp was clear before beginning another sorting cycle. The empty sorting ramp was calibrated at each of the three servo positions to prevent the movement of the sorting arm itself from being incorrectly detected as a recyclable object. These improvements helped prevent premature servo movement, unnecessary sorting commands, and interference between consecutive sorting cycles.

During an earlier continuous system test, the software successfully issued 13 sorting commands and returned to its ready state after every cycle without triggering any false jam lockouts.

**Table 3: Continuous sorting system test results.**

| Performance Metric | Result |
|---|---:|
| Total sorting commands | 19 |
| Metal sorting commands | 10 |
| Plastic sorting commands | 9 |
| Successful returns to ready state | 19 |
| False jam lockouts | 0 |
| Software-controlled sorting cycle completion rate | 100% |

The results demonstrate that the camera, AI model, servo, and mechanical assembly were successfully integrated into a repeatable autonomous sorting process. The sorting cycle completion rate represents the successful completion of software-controlled sorting cycles rather than an independently verified physical sorting accuracy.

### Evaluation Against Milestone 1 Success Criteria

The primary goals established during Milestone 1 were to develop a model capable of distinguishing between at least two recyclable materials, deploy the trained model on the Jetson, integrate the model with a mechanical sorting mechanism, and successfully demonstrate the complete system. Although numerical accuracy and inference speed requirements were not explicitly established during Milestone 1, the final testing results provide quantitative evidence of the system's performance.

**Table 4: Comparison of Milestone 1 objectives and final project results.**

| Milestone 1 Objective | Final Project Result | Status |
|---|---|---|
| Identify at least two recyclable material classes | Successfully identified aluminum cans and plastic bottles | Achieved |
| Train and validate a vision-based AI model | Correctly classified all objects in the nine recorded physical trials | Achieved |
| Deploy the trained AI model on the Jetson | Average live inference time of 27.7 ms | Achieved |
| Integrate AI classification with servo control | Automatic actuation of the sorting arm by ±45 degrees from center | Achieved |
| Test the complete robotic sorting system | Successfully completed 13 consecutive software-controlled sorting cycles during an earlier test | Achieved |
| Develop a model capable of handling object variation | Successfully classified plastic bottles not included in the training dataset | Demonstrated |
| Expand the system to additional recyclable materials | Final system focused on aluminum cans and plastic bottles | Stretch goal not implemented |

Overall, the final recycling sorting system successfully achieved the primary objectives established in Milestone 1. The project demonstrated that a relatively low-cost robotic system could use edge AI to identify and sort recyclable materials in real time. The model's ability to classify previously unseen bottles, achieve an average inference time of 27.7 milliseconds, and successfully integrate with the mechanical sorting assembly demonstrates the effectiveness of combining computer vision, deep neural networks, and autonomous robotics in a practical recycling application. While additional experimental testing would be necessary to evaluate the system's performance across a wider range of objects and operating conditions, the final prototype successfully demonstrated the feasibility of the proposed recycling sorting system.

## Limitations, Ethics & Future Work  - MM

*Known failure cases, dataset bias, privacy or safety considerations (Module 3), and what you would do next.*
### Current Limitations
- Limited object classes: The model was designed to distinguish aluminum cans from plastic bottles rather than identify all recyclable materials. Preliminary testing showed that a glass bottle could be incorrectly classified as plastic because of its similar shape. A confidence threshold alone cannot guarantee rejection of unknown objects.
- Controlled operating conditions: The current system is designed for individual items placed on a fixed platform. Changes in lighting, shadows, glare, camera position, overlapping objects or unfamiliar packaging may affect classification and sorting performance.
- Dataset size and diversity: The dataset included photographs of approximately 10 different cans and 10 different bottles, taken from multiple angles and in different conditions. Original internet images and augmentation expanded the training collection to nearly 1,000 images, but these do not represent 1,000 independent objects. The notebook uses an image-level validation split, which may overestimate performance if images of the same object appear in both training and validation sets.
- Mechanical constraints: Sorting relies on gravity, ramp angle, friction, the shape and weight of the object, and the torque of the servo. A correctly classified item may still jam, fail to slide off the platform or enter the wrong collection area.

### Ethics, Privacy, & Safety
This project demonstrates how edge AI can support recycling by automating a repetitive sorting task. However, incorrect classifications can contaminate recycling streams, and visual appearance is not a reliable indicator of an object's material composition in every case. A system intended for practical use should reject uncertain or unsupported items rather than automatically assign them to a bin.

Dataset bias is also important. Training primarily on a limited selection of beverage containers may favor certain brands, colors, shapes and levels of deformation. Testing on different packaging and using object-level train/test splits would improve the reliability of the evaluation.

The sorter performs inference locally on the Jetson, reducing the need to transmit camera footage to external services. The camera should be directed only at the sorting platform, and any released images should be checked for people, identifying details and redistribution rights. 

From a mechanical safety standpoint, the servo-driven arm creates potential pinch points. The system should be operated under supervision, with hands kept clear of the moving arm, the wiring insulated and secured, and power disconnected before maintenance or clearing jams. A physical emergency stop and protective guard would be appropriate for further development.

### Future Work
- Expand the dataset to include more independent objects, brands, sizes, lighting conditions and degrees of crushing.
- Introduce an explicit unknown-object rejection mechanism and investigate additional classes such as glass, paper and cardboard.
- Separate training, validation and test sets by physical object and evaluate the classifier on a larger, independent test set.
- Conduct repeated end-to-end sorting trials and report classification accuracy, precision, recall, inference latency, sorting success rate and throughput.
- Refine the platform angle, arm geometry and servo timing to reduce jams and improve consistency. Add an exit sensor or feedback mechanism to confirm an item has cleared the platform.
- Add physical guarding, an emergency stop and a safe response to unknown objects or mechanical faults.

## Repository Structure - MM

*A short folder tree explaining what lives where.*

```text
.
├── code/
│   ├── bottle_classifier_colab.ipynb
│   ├── capture.py
│   ├── captures.zip
│   ├── meta.json
│   ├── model_best.pt
│   └── recycling_sorter.ipynb
├── hardware/
│   ├── ME5990 BasePlate.dwg
│   ├── ME5990_Walls.dwg
│   ├── README.md
│   ├── bar.SLDPRT
│   ├── bar.STL
│   ├── bracket.SLDPRT
│   ├── bracket.STL
│   ├── camera stand.SLDPRT
│   ├── camera stand.STL
│   ├── long leg.SLDPRT
│   ├── long leg.STL
│   ├── servo bracket.SLDPRT
│   ├── servo bracket.STL
│   ├── short leg.SLDPRT
│   └── short leg.STL
├── .gitignore
├── LICENSE
├── README.md
└── requirements.txt
```

- `code/` — Model training, image collection, trained model weights, and system operation files.
  - `bottle_classifier_colab.ipynb` — Model training and evaluation notebook.
  - `capture.py` — Script for collecting images.
  - `captures.zip` — Compressed archive of captured images.
  - `meta.json` — Model metadata, class labels, and preprocessing parameters.
  - `model_best.pt` — Trained ResNet-18 model weights.
  - `recycling_sorter.ipynb` — Main notebook for real-time classification, calibration, servo control, and automated sorting.
- `hardware/` — Mechanical design and fabrication files.
  - `.dwg` files — Designs for laser-cutting the wooden components.
  - `.SLDPRT` files — Original editable SolidWorks part models.
  - `.STL` files — Exported models for 3D printing.
  - `README.md` — Additional hardware documentation.
- `.gitignore` — Excludes temporary files, virtual environments, and generated outputs from version control.
- `LICENSE` — Open-source licensing terms.
- `README.md` — Main project documentation.
- `requirements.txt` — Python dependencies and tested library versions.

## Acknowledgments & References - DM

*Credit for third-party code, pretrained models, datasets, tutorials, and NVIDIA Teaching Kit materials you built on. Link papers and repositories you used.*

[1] A. Fath, *Jetson Course Environment: Clean Installation and Class Deployment*, ver. 3. ME/EE 5990: Edge AI and Robotics, University of Vermont, Burlington, VT, USA, Fall 2026. Course instructional material.

[2] A. Fath, *NVIDIA Jetson Orin Nano: Headless Lab Setup Guide — WiFi Hotspot, Virtual Environment, and Auto JupyterLab*. ME 5990: Edge AI and Robotics, University of Vermont, Burlington, VT, USA, Fall 2026. Course instructional material.

[3] NVIDIA Corporation, "Quick Start Guide," *Jetson Orin Nano Developer Kit User Guide*, JetPack 7.2.1. [Online]. Available: [NVIDIA Jetson Orin Nano Quick Start Guide](https://docs.nvidia.com/jetson/orin-nano-devkit/user-guide/latest/quick_start.html). Accessed: Dec. 3, 2026.

<a id="ref1"></a>[1] OECD (2022). *Global Plastics Outlook: Economic Drivers, Environmental Impacts and Policy Options.* OECD Publishing, Paris. https://doi.org/10.1787/de747aef-en  
<a id="ref2"></a>[2] Ellen MacArthur Foundation. *Artificial intelligence for recycling: AMP Robotics* (circular economy case study). https://ellenmacarthurfoundation.org/circular-examples/artificial-intelligence-for-recycling-amp-robotics  
<a id="ref3"></a>[3] Yang, M. & Thung, G. (2016). *Classification of Trash for Recyclability Status.* Stanford CS229 Project Report. https://cs229.stanford.edu/proj2016/report/ThungYang-ClassificationOfTrashForRecyclabilityStatus-report.pdf  
<a id="ref4"></a>[4] Mao, W.-L., Chen, W.-C., Wang, C.-T. & Lin, Y.-H. (2021). Recycling waste classification using optimized convolutional neural network. *Resources, Conservation and Recycling*, 164, 105132. https://doi.org/10.1016/j.resconrec.2020.105132

## AI-Use Disclosure - DM

From the start, our team planned to train a convolutional neural network (CNN) in Google Colab to tell aluminum cans from plastic bottles. Claude (Anthropic) helped bridge the gap between that plan and a working model by writing large sections of the code in our Colab notebook (bottle_classifier_colab.ipynb), including:

Setting up data augmentation, the pretrained ResNet-18 model, and the training loop
Evaluating the model and applying the 60% confidence cutoff for "neither"
Exporting the model and checking that the Jetson's image processing matches training

We ran every cell ourselves and verified the model by testing it on cans and bottles it had never been trained on. When parts of the code were noticeably inefficient, we used follow-up prompts and analysis with Claude to streamline them. Claude also helped us find step-by-step resources for moving the trained model from Colab onto the Jetson.

As required since Milestone 2, we made a flowchart of this AI-assisted code to show we understand how it works:

📄 **[Flowchart: Colab Training Notebook](code/colab_training_flowchart.md)**

Claude and ChatGPT were used for general troubleshooting throughout the entire project, both for debugging code and for fixing general bugs on the Jetson. AI also lightly assisted with formatting and writing this report.

## License - MM
*Name of the license, with a LICENSE file in the repository root.*

The project code is released under the MIT License. This license permits use, modification and redistribution of the code, provided the original copyright and license notices are retained. The software is provided as-is, without warranty.

Third-party libraries, pretrained model weights, datasets and teaching materials remain subject to their respective licenses and terms of use. Only materials that the team has permission to distribute are included in the public release. The licensing of the trained model weights and hardware design files is documented separately where applicable.
