<<<<<<< HEAD
# PiDog Hand Gesture Recognition and Control

**Course:** ITAI-2374 – Robot Operating Systems & Platforms  
**Student:** Christian Mpabuka  
**Instructor:** Professor Sitaram Ayyagari  
**Platform:** SunFounder PiDog V2 + Raspberry Pi 5

## Project Summary

This project explores a camera-based human–robot interaction system. The Raspberry Pi camera captures a hand, MediaPipe's pretrained Hand Landmarker estimates 21 hand landmarks, and custom Python logic uses landmark positions to classify a small set of hand signs. A gesture-to-command layer maps the labels to PiDog behaviors.

## Gesture-to-Command Design

| Hand sign | Gesture label | Intended command |
|---|---|---|
| Open palm | `STOP` | Stop queued body motion |
| Thumbs up | `HAPPY` | Wag tail |
| Closed fist | `SIT` | Sit |
| One finger | `STAND` | Stand |
| Two fingers | `FORWARD` | One short forward step |
| Three fingers | `BACKWARD` | One short backward step |

The classifier is a geometric/rule-based baseline. It does not train a new neural network. MediaPipe's hand landmark detector is pretrained.

## Architecture

`Pi Camera → Picamera2 → RGB frame → MediaPipe Hand Landmarker → 21 landmarks → gesture rules → stability/cooldown logic → PiDog action`

## Repository Contents

- `src/main.py` – Picamera2-based controller with gesture recognition and PiDog action calls.
- `src/gesture_control_opencv.py` – earlier OpenCV `VideoCapture` implementation retained for development history.
- `notebooks/` – supplied development notebook.
- `setup/` – Raspberry Pi, SunFounder, camera, and Python environment setup notes.
- `docs/development_report.md` – end-to-end project development report.
- `docs/troubleshooting.md` – issues encountered and troubleshooting notes.
- `results/demo-video.md` – demonstration-video evidence and limitations.
- `requirements.txt` – Python package dependencies to install/verify on the Pi.

## Setup and Run

Read these documents in order:

1. [Raspberry Pi setup](setup/raspberry_pi_setup.md)
2. [SunFounder installation](setup/sunfounder_installation.md)
3. [Camera setup](setup/camera_setup.md)
4. [Python environment](setup/python_environment.md)
5. [Run and safety notes](setup/run_instructions.md)

## Model File

The MediaPipe model is expected at:

`models/hand_landmarker.task`

The model file is not included in this repository. Follow the official MediaPipe model download instructions and place the downloaded file at the path above. Do not commit credentials, API keys, Wi-Fi passwords, or private configuration files.

## Verification Status

- Raspberry Pi 5 and PiDog V2 were used for the project.
- SunFounder PiDog components initialized in the recorded development session.
- The OV5647 camera was detected by Raspberry Pi camera utilities.
- OpenCV `VideoCapture(0)` did not reliably read camera frames in an earlier test; Picamera2 was then used in the notebook and the Picamera2 controller.
- The notebook contains a live preview/classification loop and a separate optional manual PiDog action test.
- The Picamera2 controller contains code to send stable recognized gestures to PiDog actions.
- Do not treat all six mappings as fully validated until each has been tested repeatedly on the actual robot.

## Safety

A camera gesture is not a safety-rated emergency stop. Keep the physical power switch reachable, test on a clear flat surface, use short movement steps, and supervise the robot. Test `STOP` behavior before movement commands.
=======
# AI-Robotics-Portfolio
Applied AI, Machine Learning, Software Development, and Robotics Projects.
Technologies: Python, Raspberry Pi 5, Robotics Hardware


# Final Project PiDog Hand Gesture Recognition

Technologies: Python, MediaPipe, OpenCV, Raspberry Pi 5

A robotics project focused on developing a hand gesture recognition system that translates human hand movements into commands for a SunFounder PiDog robot.

Key objectives:

Detect and recognize hand gestures using computer vision.

Translate recognized gestures into robot commands.

Explore human-robot interaction.

Integrate computer vision with Raspberry Pi robotics hardware.

Project folder: Robotics/PiDog-Gesture-Recognition/

Hands-on exploration of robotics hardware, software configuration, robot movement, sensors, and autonomous interaction.

Project folder: Robotics/

Academic Development

# My Applied AI & Robotics studies include practical work in:

Artificial Intelligence

Machine Learning

Computer Vision

Robotics and Autonomous Systems

Natural Language Processing

Software Development

Human-Robot Interaction

# What You Will Find in This Repository

Each project is organized with its own documentation, source code, setup instructions, and results where available.

I aim to document not only the final outcome but also the development process, challenges, lessons learned, and opportunities for improvement.
>>>>>>> 90aaa75eaa9980612d56409271d984398208d443
