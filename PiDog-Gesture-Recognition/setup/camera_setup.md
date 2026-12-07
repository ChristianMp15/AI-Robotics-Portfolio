# Stage 3 – Raspberry Pi Camera Setup

The gesture project uses a camera to capture the user's hand. The development environment detected an OV5647 camera module using Raspberry Pi camera utilities.

## 1. Check camera detection

```bash
rpicam-hello --list-cameras
```

If the camera is detected, note the sensor name and supported modes.

## 2. Preview test

```bash
rpicam-hello
```

Stop the preview with the documented keyboard shortcut or close the preview window.

## 3. Why Picamera2 was selected

During development, OpenCV `cv2.VideoCapture(0)` did not reliably return frames from the Raspberry Pi camera. The project therefore moved to Picamera2, the Raspberry Pi camera interface.

## 4. Picamera2 smoke test

Run this on the Raspberry Pi desktop/session where camera access is available:

```python
from picamera2 import Picamera2
import time

camera = Picamera2()
config = camera.create_video_configuration(
    main={"size": (640, 480), "format": "RGB888"}
)
camera.configure(config)
camera.start()
time.sleep(2)
frame = camera.capture_array()
print(frame.shape)
camera.stop()
camera.close()
```

Expected shape is typically `(480, 640, 3)` for this configuration.

## 5. Camera troubleshooting

- Close other applications using the camera.
- Confirm the camera ribbon is fully seated and oriented correctly.
- Re-run `rpicam-hello --list-cameras`.
- Check that the current user has access to camera devices.
- Prefer Picamera2 for the Pi camera if `VideoCapture(0)` fails.
- Ensure RGB/BGR conversions are correct before passing frames to MediaPipe/OpenCV.
