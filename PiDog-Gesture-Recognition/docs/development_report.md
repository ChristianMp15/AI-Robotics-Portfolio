# Development Report: PiDog Hand Gesture Recognition and Control

**Student:** Christian Mpabuka  
**Course:** ITAI-2374 – Robot Operating Systems & Platforms  
**Instructor:** Professor Sitaram Ayyagari  
**Project:** Hand Gesture Recognition and Control for the SunFounder PiDog Robot

## 1. Project purpose

The project explores human–robot interaction by using hand signs as a visual input method for a SunFounder PiDog V2 robot. The user presents a hand to the robot's camera. Software detects the hand, estimates landmark locations, classifies the pose, and maps the resulting label to a robot command.

The work combines Raspberry Pi hardware, Linux setup, Python development, computer vision, and a robotics control library.

## 2. Hardware and software

- Raspberry Pi 5
- SunFounder PiDog V2
- OV5647 camera module
- Raspberry Pi OS
- Python 3
- SunFounder PiDog Python library and Robot HAT software
- Picamera2
- OpenCV
- MediaPipe Hand Landmarker
- Jupyter Notebook

## 3. Initial hardware and operating-system preparation

The development began by preparing Raspberry Pi OS on a microSD card and configuring the Raspberry Pi for use with the PiDog platform. The Pi was subsequently accessed remotely from a Windows computer using PowerShell and SSH. The PiDog V2 distinction matters because SunFounder documents V2 as compatible with Raspberry Pi 5, while the standard version is not.

The initial platform setup follows SunFounder's documented workflow: install Raspberry Pi OS, configure network and remote access, install required modules, and calibrate the robot. The official instructions are linked in the repository's setup documents.

## 4. SunFounder software installation and first tests

The software stack includes Robot HAT, Vilib, and the PiDog Python library. SunFounder also documents an I2S audio setup step for speaker support. The project used the official PiDog examples as the starting point for understanding the robot's initialization and built-in behaviors.

During a recorded session, initialization messages appeared for Robot HAT, IMU, RGB strip, dual-touch sensor, sound-direction sensor, sound effects, and ultrasonic components. These messages indicated that the library initialized those components in that session. Individual sensor performance still requires separate tests.

The SunFounder voice-active dog example, `20_voice_active_dog_gpt.py`, was also reviewed as a possible future integration point for combining voice and gesture input. The gesture project remained focused on hand signs.

## 5. Camera setup and troubleshooting

The OV5647 camera was detected by Raspberry Pi camera utilities. An earlier attempt to use OpenCV `VideoCapture(0)` did not reliably return frames. The development therefore moved toward Picamera2, which accesses the Raspberry Pi camera stack directly.

The supplied notebook uses Picamera2 to configure a 640 × 480 RGB888 video stream, start the camera, and capture frames for processing.

## 6. Python environment and hand landmark model

A dedicated Python virtual environment named `gesture_env` was used. OpenCV and MediaPipe were installed and their imports/version information were checked. The MediaPipe task model `hand_landmarker.task` was placed in the gesture project’s `models` directory.

MediaPipe's pretrained Hand Landmarker estimates 21 landmarks on a detected hand. These landmarks represent key locations such as fingertips and finger joints.

## 7. Gesture classification

The notebook implements a custom rule-based classifier. It compares the normalized vertical coordinates of each fingertip with the corresponding proximal/intermediate finger joint to estimate whether a finger is extended. The thumb uses a basic horizontal-coordinate heuristic that depends on handedness and camera mirroring.

The gesture labels map to these intended commands:

| Gesture | Label | Intended PiDog behavior |
|---|---|---|
| Open palm | `OPEN_PALM` | Stop |
| Thumbs up | `THUMBS_UP` | Wag tail |
| Closed fist | `FIST` | Sit |
| One finger | `ONE_FINGER` | Stand |
| Two fingers | `TWO_FINGERS` | Forward |
| Three fingers | `THREE_FINGERS` | Backward |

The notebook uses a rolling five-frame history and accepts a stable label when at least four of the recent labels agree. The Picamera2 controller uses a four-frame stable gesture window and a command cooldown.

## 8. Robot-control integration

The supplied Picamera2 controller initializes `Pidog()`, starts Picamera2, loads the MediaPipe model, classifies each camera frame, and calls PiDog action functions for stable recognized gestures. The action mapping in that controller uses `STOP`, `HAPPY`, `SIT`, `STAND`, `FORWARD`, and `BACKWARD`.

A separate earlier script uses OpenCV `VideoCapture` and includes additional left/right pointing gestures. The OpenCV version is retained in the repository as development history; Picamera2 is the intended camera path for the Raspberry Pi camera.

The notebook itself keeps its live preview separate from robot actuation. Its optional PiDog action test is commented out and must be validated independently. The existence of action calls in a script is not, by itself, proof that every gesture-command pair worked consistently on the physical robot.

## 9. Challenges encountered

1. Camera compatibility: OpenCV `VideoCapture(0)` did not reliably capture from the camera, prompting a move to Picamera2.
2. MediaPipe setup: the hand-landmarker task model had to be downloaded and placed in the expected project path.
3. File permissions: the voice-assistant example initially could not read `secret.py` because it was root-owned with restrictive permissions; ownership was corrected.
4. Image-file permissions: a later voice-assistant run reported a permission error writing `./img_input.jpeg`.
5. Gesture robustness: thumb direction, mirrored images, lighting, hand orientation, and occlusion can affect classification.
6. Hardware validation: each action must be tested separately and under safe conditions.

## 10. Demonstration evidence and verification

A final demonstration video was supplied with the project materials. It shows the PiDog in a classroom demonstration and includes a visual overlay identifying a one-finger gesture with the `stand` command. This supports that a one-finger/stand demonstration was presented. The video should not be used to claim that all six gestures were fully validated unless the complete recording clearly shows each successful physical response.

The code and notebook support the development architecture. The notebook demonstrates camera-based detection and gesture-label preview; the Picamera2 controller contains the action integration. The final portfolio should record a separate test result for every gesture, including whether the classifier label was correct and whether the robot performed the intended action.

## 11. What I learned

- How to prepare and remotely access a Raspberry Pi.
- How the SunFounder PiDog software stack is installed and initialized.
- How to troubleshoot a camera path on Raspberry Pi.
- How MediaPipe represents a hand using 21 landmarks.
- How to create a transparent rule-based gesture classifier.
- How to separate camera processing, gesture classification, command mapping, and robot control.
- Why stable-frame voting, cooldowns, and physical safety procedures matter in robotics.

## 12. Future work

- Calibrate the thumb heuristic for mirrored video and both hands.
- Normalize landmark coordinates using wrist position and hand size.
- Collect a labeled dataset and train/evaluate a separate classifier such as Random Forest or SVM.
- Measure precision, recall, per-class accuracy, and response time.
- Add explicit safety-state handling and a reliable physical stop procedure.
- Test each gesture repeatedly and record evidence.
- Consider shared command routing for voice and gesture inputs.

## 13. Conclusion

This project developed a practical pathway for controlling a SunFounder PiDog robot through hand gestures. It combined Raspberry Pi setup, SunFounder hardware/software, camera troubleshooting, MediaPipe landmark detection, custom Python classification rules, and PiDog action calls. The result is a useful foundation for human–robot interaction and further AI/robotics experimentation. Further repeatable testing is needed before describing every gesture-action mapping as fully operational.
