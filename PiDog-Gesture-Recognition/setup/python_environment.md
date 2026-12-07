# Stage 4 – Python Environment and MediaPipe Model

The project uses Python, OpenCV, MediaPipe Tasks, and Picamera2. The Raspberry Pi project notes identify a virtual environment named `gesture_env` and a model file named `hand_landmarker.task`.

## Create and activate the environment

```bash
python3 -m venv ~/gesture_env --system-site-packages
source ~/gesture_env/bin/activate
python -m pip install --upgrade pip
```

`--system-site-packages` allows the virtual environment to access system-installed packages such as Picamera2 when that is how it is installed on Raspberry Pi OS. If your setup differs, follow the Picamera2 packaging guidance for your OS.

## Install Python packages

```bash
python -m pip install opencv-python mediapipe
```

Picamera2 is commonly installed through Raspberry Pi OS packages:

```bash
sudo apt install python3-picamera2
```

If the virtual environment cannot import Picamera2, confirm it was created with `--system-site-packages` and that the OS package is installed.

## Verify imports

```bash
python -c "import cv2, mediapipe; print(cv2.__version__); print(mediapipe.__version__)"
python -c "from picamera2 import Picamera2; print('Picamera2 OK')"
python -c "from pidog import Pidog; print('PiDog import OK')"
```

## MediaPipe Hand Landmarker model

The notebook expects:

```text
~/pidog_gesture/models/hand_landmarker.task
```

Create the folder if needed:

```bash
mkdir -p ~/pidog_gesture/models
```

Download the official MediaPipe Hand Landmarker task model from the MediaPipe documentation/model links and save it as `hand_landmarker.task` in that folder. Do not rename an unrelated model file to this name.

## Important distinction

MediaPipe's Hand Landmarker is pretrained and estimates 21 hand landmarks. The project’s gesture classification is custom Python rule logic that checks finger extension from those landmarks. The supplied notebook does not train a new neural network or a custom machine-learning classifier.
