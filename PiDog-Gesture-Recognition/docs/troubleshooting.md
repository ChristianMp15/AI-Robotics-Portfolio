# Development Troubleshooting Log

This log consolidates the issues recorded during development. It distinguishes observed issues from suggested remedies.

## 1. Raspberry Pi OS and access

- Raspberry Pi OS was written to a microSD card.
- The Pi was later accessed remotely from Windows PowerShell over SSH.
- A virtual environment was used for the gesture project.

## 2. Camera access

**Observed:** Raspberry Pi camera utilities detected an OV5647 camera. An earlier OpenCV `VideoCapture(0)` test did not successfully read frames.

**Response:** The notebook and later controller use Picamera2 to capture frames directly from the Raspberry Pi camera stack.

**Troubleshooting:** Check `rpicam-hello --list-cameras`, close other camera clients, confirm ribbon seating, and test Picamera2 independently.

## 3. MediaPipe model

**Observed:** The project downloaded/placed `hand_landmarker.task` under the gesture project model directory.

**Troubleshooting:** Confirm the file exists at the configured path and is readable by the user running Python. Do not confuse the task model with a Python package.

## 4. Python package imports

**Observed:** MediaPipe and OpenCV imports were tested in the gesture environment. Picamera2 was used in the later notebook/controller design.

**Troubleshooting:** Confirm the virtual environment is active and check each import separately. Picamera2 may need to be installed through apt and exposed to the venv with `--system-site-packages`.

## 5. File ownership and permissions

**Observed:** The SunFounder GPT example initially could not read `examples/secret.py` because the file was owned by root with restrictive permissions. Ownership was corrected for the project user.

**Observed:** A later voice-assistant run reported `Permission denied: './img_input.jpeg'`.

**Troubleshooting:** Check ownership and write permissions of the working directory before changing file permissions. Do not make secrets world-readable; keep API keys out of Git.

## 6. Gesture reliability

- Finger extension checks assume an approximately upright hand and a palm facing the camera.
- The thumb rule is sensitive to handedness and mirrored camera frames.
- Lighting, hand angle, occlusion, and distance can affect detection.
- Multi-frame voting/cooldown logic is used in the controller to reduce flickering and repeated commands.

## 7. Robot action validation

The notebook's action test is manual and commented out. The Picamera2 controller contains calls such as `dog.do_action(...)`, `dog.body_stop()`, and `dog.wait_all_done()`. Confirm the API and action names on the installed PiDog version and test safely. A successful import or component initialization does not prove that each movement is safe or correct.
