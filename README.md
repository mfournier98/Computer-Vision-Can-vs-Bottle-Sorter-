# Computer Vision Can vs. Bottle Sorter - MF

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

## Overview & Motivation -DM

*The problem, why it matters (industry or research), key features, and which course modules (M1–M6) the project integrates (at least two).*

Our project addresses the recycling industry's need for better sorting, which produces cleaner recycling. Recycling facilities use some automated mechanical systems to sort material, but they also rely on workers who stand beside the line and pick out specific materials by eye. These workers have to reach in, grab the right items, and manually sort them or remove contaminants. The job is difficult to fill and unpleasant to work.

With edge AI, a camera can replace the worker's eyes and mechanical arms can replace their hands. This produces higher-quality recycling that benefits the environment and frees up human labor for other tasks. It can also lower the cost of recycling and make recycling processes more widely available. The key features of this project are a high-mounted camera that feeds images to a neural network running on a Jetson, and a servo-actuated mechanical arm at the base of the ramp that sorts the materials.

This project draws on several course modules, particularly **Module 2: Vision Deep Neural Networks** and **Module 4: Autonomous Robotics**. It relies on a neural network our team created and trained on bottles and cans. A product used by recycling plants would rely on a similar but more robust system that can target whichever materials the plant needs. Our system uses a simple servo as a proof of concept for sorting. A product deployed at recycling plants would use an autonomous robotic arm that can grab or redirect specific materials.
## Demo - MF
<p align="center">
  <img width="420" height="340" alt="GIF 2 (1)" src="https://github.com/user-attachments/assets/10dd941b-684e-4128-be64-82c17bd7447c" />
  <img width="420" height="340" alt="GIF 4" src="https://github.com/user-attachments/assets/2b88e40f-e0c0-4d15-830a-b3f801c7c2d1" />

</p>


Link to full demo video with project explanation:
```
https://drive.google.com/file/d/1Z0MDnS_8vyau_BDHRUOL6N-i74xU6LeT/view?usp=sharing
```


## System Architecture - MF
<p align="center">
  <img width="541" height="842" alt="image" src="https://github.com/user-attachments/assets/2fdc5072-7143-446d-a8cf-9c937dfc5cbb" />
</p>

## Hardware - MM
The recycling sorter uses an NVIDIA Jetson Orin Nano for image classification and servo control. A USB webcam mounted above the sorting platform captures images of incoming recyclables. A single servo beneath the platform rotates a 3D-printed arm to direct aluminum cans and plastic bottles into separate collection areas. The inclined platform uses gravity to move items through the sorting system.
### Bill of Materials
| Component | Quantity | Purpose |
| --- | ---: | --- |
| NVIDIA Jetson Orin Nano Developer Kit | 1 | Runs the vision model and controls the servo |
| Jetson power supply | 1 | Powers the Jetson independently of the servo |
| Logitech USB webcam | 1 | Captures images of the sorting platform |
| SG90 micro servo motor | 1 | Rotates the sorting arm between three positions |
| L298N motor driver module | 1 | Provides the 5 V supply connection |
| Battery pack | 1 | Supplies the external servo power circuit |
| Breadboard | 1 | Provides shared ground and wiring connections |
| Jumper wires | As needed | Connect the Jetson, servo and power circuit |
| Laser-cut wood base, sidewalls and overhead camera mount | 1 assembly | Supports the recycling items and positions the camera |
| 3D-printed PLA sorting arm| 1 | Directs objects|
| 3D-printed PLA servo mounting bracket | 1 | Secures the servo beneath the platform |
| 3D-printed PLA camera mounting bracket | 1 | Secures the overhead camera mount above the platform |
| 3D-printed support legs | 2 | Hold the platform at an incline |
| Mounting screws and hardware | As needed | Secure the servo and assembly |
| Hot glue and painters tape | As needed | Secure the servo and assembly |

*Need to check if we have legs. Need CAD files. Check screws. Add big post thing. *

### Mechanical Assembly
The base, sidewalls and overhead camera mount were designed in SolidWorks and laser-cut from wood. The sidewalls constrain the objects to the camera's field of view and guide them toward the sorting arm. The arm and servo bracket were 3D-printed from PLA. The servo is mounted under the base, with its output shaft passing through the platform and connecting to the arm. The arm rotates 45° in either direction from its neutral position, opening one path while blocking the other.

<img width="647" height="592" alt="cad overhead" src="https://github.com/user-attachments/assets/39c56795-1722-4463-aff5-4cc8e0ee3833" />

*Figure 2: SolidWorks assembly showing the camera mount, base, sidewalls and actuated arm, labelled.*

<img width="722" height="477" alt="cad under" src="https://github.com/user-attachments/assets/53e77140-524b-4c8e-9a6c-f3a063df4322" />

*Figure 3: Underside view of the platform showing the servo mounting location.*

ADD HERE!
*Figure 4: Full system built with all componets.*

The mechanical design files of required components are available in the [hardware directory](hardware/), including the SolidWorks files, STL files for the arm, bracket and legs, and laser-cutting files for the wooden components.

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

<img width="745" height="470" alt="wiring" src="https://github.com/user-attachments/assets/2823c12d-5c00-4ef4-8a85-dafa661f977c" />

*Figure 5: Close-up image of wiring connections.*

Safety Note: Disconnect both power supplies before changing wiring. Do not connect the external 5 V supply to the Jetson's GPIO or power pins. Verify the servo accepts the Jetson's 3.3 V PWM signal, and configure pin 32 for hardware PWM. Keep hands clear of the arm during operation.
*Bill of materials (Jetson Orin Nano kit parts plus any additional hardware), photos of the robot or setup, wiring notes, and CAD/3D-print files or links.*

## Software & Libraries - DM

*A table of every library or framework used, with version and purpose. Include JetPack, OS, Python, and ROS 2 distribution versions.*

The model is **trained in Google Colab** and **runs on the Jetson**. The two environments are listed separately: you only need the Jetson libraries to run the sorter.

### On the Jetson (required to run the system)

| Library / Framework | Version | Purpose |
| --- | --- | --- |
| JetPack (L4T) | 4.6.1 (L4T R32.7.1) | Jetson board support package: CUDA, cuDNN, TensorRT, drivers |
| OS | Ubuntu 18.04 LTS (aarch64) | Jetson operating system |
| Python | 3.6.9 | Runs the classification and sorting script |
| CUDA / cuDNN | 10.2 / 8.2.1 | GPU acceleration for inference (included with JetPack) |
| ROS 2 | Not used | Not needed; the camera, model, and servo all run in one Python script |
| PyTorch | _[version]_ | Loads the trained model weights and runs inference |
| torchvision | _[version]_ | Model architecture and image transforms (must match training) |
| OpenCV | _[version]_ | Camera capture and image preprocessing |
| NumPy | _[version]_ | Image array handling |
| Jetson.GPIO | _[version]_ | PWM signal on header pin 32 to drive the sorting servo |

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

## Installation - MM *EDIT THIS!*
*Step-by-step, copy-paste commands in code blocks, from a fresh Jetson to a ready environment. Include how to obtain model weights and datasets.*

### 1. Set Up the NVIDIA Jetson Orin Nano

Follow the official [NVIDIA Jetson Orin Nano Quick Start Guide](https://docs.nvidia.com/jetson/orin-nano-devkit/user-guide/latest/quick_start.html) to configure the Jetson and install JetPack.

Connect the USB webcam and wire the servo motor according to the instructions provided in the [Hardware](#hardware) section.

### 2. Download the Project Files

Clone this GitHub repository onto the Jetson:

```bash
git clone YOUR_REPOSITORY_URL
cd YOUR_REPOSITORY_NAME
```

Alternatively, download the repository by selecting **Code → Download ZIP** at the top of this GitHub page and extract the files onto the Jetson.

The project is implemented using Jupyter notebooks. The primary notebooks are:
*CHECK THIS!*
| Notebook | Purpose |
| --- | --- |
| `bottle_classifier_colab.ipynb` | Model training and evaluation using Google Colab |
| `recycling_sorter_exit_hold_v2.ipynb` | Real-time image classification and servo control on the Jetson |

### 3. Install Dependencies

Install the required Python libraries listed in the [Software & Libraries](#software--libraries) section.

```bash
python3 -m pip install -r requirements.txt
```

PyTorch and torchvision must be compatible with the installed JetPack version. Refer to the [NVIDIA PyTorch Installation Guide](https://docs.nvidia.com/deeplearning/frameworks/install-pytorch-jetson-platform/) for installation instructions.

### 4. Obtain the Model and Dataset

The trained model weights and associated files are available in the [models directory](models/).

The training dataset can be obtained from the [data directory](data/) or recreated by collecting images of aluminum cans and plastic bottles using the webcam and sorting platform.

Users who wish to retrain or modify the classification model can open `bottle_classifier_colab.ipynb` in [Google Colab](https://colab.research.google.com/) and execute the notebook cells sequentially.

Retraining is not necessary if using the provided trained model.

### 5. Launch JupyterLab

On the Jetson, start JupyterLab:

```bash
sudo systemctl start jupyterlab
```

Open `recycling_sorter_exit_hold_v2.ipynb` in JupyterLab.

The system is now ready for initialization. Follow the instructions in the [Usage / How to Run](#usage--how-to-run) section to calibrate and operate the recycling sorter.


## Usage / How to Run - MF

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
   

## Results & Evaluation - MF

*Quantitative results against the success criteria you set in Milestone 1 (e.g., accuracy, precision/recall, FPS or latency on the Jetson, task success rate over N trials), with tables or plots.*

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

## Acknowledgments & References - DM

*Credit for third-party code, pretrained models, datasets, tutorials, and NVIDIA Teaching Kit materials you built on. Link papers and repositories you used.*

## AI-Use Disclosure - DM

*Which AI tools you used and for what, plus links to the flowcharts of AI-assisted code (as required since Milestone 2).*

## License - MM
*Name of the license, with a LICENSE file in the repository root.*

The project code is released under the MIT License. This license permits use, modification and redistribution of the code, provided the original copyright and license notices are retained. The software is provided as-is, without warranty.

Third-party libraries, pretrained model weights, datasets and teaching materials remain subject to their respective licenses and terms of use. Only materials that the team has permission to distribute are included in the public release. The licensing of the trained model weights and hardware design files is documented separately where applicable.
