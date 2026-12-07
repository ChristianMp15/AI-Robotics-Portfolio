# Stage 5 – Run the Gesture Controller

## Repository layout on the Raspberry Pi

The supplied controller expects this layout:

```text
~/pidog_gesture/
├── gesture_control_picamera.py
└── models/
    └── hand_landmarker.task
```

## Copy the project files

After transferring the repository to the Pi, enter the project folder and activate the environment:

```bash
cd ~/pidog_gesture
source ~/gesture_env/bin/activate
```

## Run

```bash
python gesture_control_picamera.py
```

The Picamera2 version initializes PiDog, starts the camera, loads MediaPipe, displays recognized gestures, and calls the PiDog action functions when a stable gesture is detected. Press `q` in the preview window to exit.

## Safety

- Start with the robot on a clear, flat, stable surface.
- Keep movement commands short and supervise every test.
- Keep the physical power switch reachable.
- A camera-based STOP gesture is not a safety-rated emergency stop.
- Verify the installed PiDog action API and test each action independently before enabling movement.
- Stop immediately if the robot behaves unexpectedly.
