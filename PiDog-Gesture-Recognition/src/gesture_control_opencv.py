#!/usr/bin/env python3
"""
Gesture-Based Human-Robot Interaction for SunFounder PiDog V2.

Gestures:
  Open palm       -> STOP request
  Thumbs up       -> wag tail
  Closed fist     -> sit
  One finger      -> stand
  Two fingers     -> walk forward (one short step)
  Three fingers   -> walk backward (one short step)
  Horizontal index pointing -> turn left/right (best-effort)

Run from ~/pidog_gesture with gesture_env activated:
  python gesture_control.py

Camera note:
This version uses OpenCV VideoCapture. If your camera is only available
through Raspberry Pi's libcamera/Picamera2 stack, the camera backend may
need to be changed after testing.
"""

import time
from collections import deque

import cv2
import mediapipe as mp
from pidog import Pidog


# -------------------- Settings --------------------
CAMERA_INDEX = 0
MODEL_PATH = "models/hand_landmarker.task"
FRAME_WIDTH = 640
FRAME_HEIGHT = 480
STABLE_FRAMES = 5
COMMAND_COOLDOWN_SECONDS = 1.5
MOVEMENT_SPEED = 20

# Start with short, supervised movements on a clear, flat surface.
# A camera gesture is NOT a safety-rated emergency stop.


# -------------------- Gesture recognition --------------------
def recognize_gesture(hand):
    """Classify a single MediaPipe hand's 21 landmarks."""

    # Finger extension checks assume the palm faces the camera
    # and the hand is approximately upright.
    index_up = hand[8].y < hand[6].y
    middle_up = hand[12].y < hand[10].y
    ring_up = hand[16].y < hand[14].y
    pinky_up = hand[20].y < hand[18].y

    fingers = [index_up, middle_up, ring_up, pinky_up]

    thumb_tip = hand[4]
    thumb_ip = hand[3]

    # Open palm: all four fingers extended.
    if all(fingers):
        return "STOP"

    # Thumbs-up: other fingers curled, thumb tip above thumb IP.
    if not any(fingers) and thumb_tip.y < thumb_ip.y - 0.04:
        return "HAPPY"

    # Fist: all four fingers curled.
    if not any(fingers):
        return "SIT"

    # One finger: upright index = stand; horizontal index = turn.
    if fingers == [True, False, False, False]:
        index_tip = hand[8]
        index_mcp = hand[5]
        dx = abs(index_tip.x - index_mcp.x)
        dy = abs(index_tip.y - index_mcp.y)

        if dx > dy * 1.3:
            # Camera image is mirrored before display. This is a
            # best-effort left/right mapping; verify during testing.
            return "LEFT" if index_tip.x < index_mcp.x else "RIGHT"
        return "STAND"

    if fingers == [True, True, False, False]:
        return "FORWARD"

    if fingers == [True, True, True, False]:
        return "BACKWARD"

    return None


# -------------------- PiDog actions --------------------
def execute_gesture(dog, action):
    """Execute one short action. STOP clears queued body actions."""

    print(f"Gesture recognized: {action}")

    if action == "STOP":
        dog.body_stop()
        print("Stop requested. If the robot is still moving, use its physical power switch.")
        return

    if action == "HAPPY":
        dog.do_action("wag_tail", step_count=3, speed=35)
    elif action == "SIT":
        dog.do_action("sit", speed=25)
    elif action == "STAND":
        dog.do_action("stand", speed=25)
    elif action == "FORWARD":
        dog.do_action("forward", step_count=1, speed=MOVEMENT_SPEED)
    elif action == "BACKWARD":
        dog.do_action("backward", step_count=1, speed=MOVEMENT_SPEED)
    elif action == "LEFT":
        dog.do_action("turn_left", step_count=1, speed=MOVEMENT_SPEED)
    elif action == "RIGHT":
        dog.do_action("turn_right", step_count=1, speed=MOVEMENT_SPEED)
    else:
        return

    dog.wait_all_done()


def draw_landmarks(frame, hand):
    height, width = frame.shape[:2]
    for point in hand:
        x = int(point.x * width)
        y = int(point.y * height)
        cv2.circle(frame, (x, y), 5, (0, 255, 0), -1)


def main():
    print("Initializing PiDog...")
    dog = Pidog()

    detector = None
    camera = None

    try:
        base_options = mp.tasks.BaseOptions(model_asset_path=MODEL_PATH)
        options = mp.tasks.vision.HandLandmarkerOptions(
            base_options=base_options,
            running_mode=mp.tasks.vision.RunningMode.VIDEO,
            num_hands=1,
            min_hand_detection_confidence=0.6,
            min_hand_presence_confidence=0.6,
            min_tracking_confidence=0.6,
        )
        detector = mp.tasks.vision.HandLandmarker.create_from_options(options)

        camera = cv2.VideoCapture(CAMERA_INDEX)
        camera.set(cv2.CAP_PROP_FRAME_WIDTH, FRAME_WIDTH)
        camera.set(cv2.CAP_PROP_FRAME_HEIGHT, FRAME_HEIGHT)

        if not camera.isOpened():
            raise RuntimeError(
                f"OpenCV could not open camera index {CAMERA_INDEX}. "
                "Try another camera index or use Picamera2."
            )

        history = deque(maxlen=STABLE_FRAMES)
        last_action = None
        last_command_time = 0.0

        print("\nPiDog Gesture Controller is running.")
        print("Show one hand to the camera. Press Q in the camera window to quit.")
        print("Test while supervising the robot on a clear, flat surface.\n")

        while True:
            ok, frame = camera.read()
            if not ok:
                print("Could not read a camera frame.")
                break

            frame = cv2.flip(frame, 1)
            rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
            image = mp.Image(image_format=mp.ImageFormat.SRGB, data=rgb)
            timestamp_ms = time.monotonic_ns() // 1_000_000

            result = detector.detect_for_video(image, timestamp_ms)
            gesture = None

            if result.hand_landmarks:
                hand = result.hand_landmarks[0]
                gesture = recognize_gesture(hand)
                draw_landmarks(frame, hand)

            history.append(gesture)
            stable_gesture = None

            if (
                len(history) == STABLE_FRAMES
                and history[0] is not None
                and all(item == history[0] for item in history)
            ):
                stable_gesture = history[0]

            label = stable_gesture or "Show a hand / hold a gesture"
            cv2.putText(
                frame, f"GESTURE: {label}", (15, 38),
                cv2.FONT_HERSHEY_SIMPLEX, 0.65, (0, 255, 0), 2
            )
            cv2.putText(
                frame, "Q = QUIT", (15, 72),
                cv2.FONT_HERSHEY_SIMPLEX, 0.55, (255, 255, 255), 2
            )

            now = time.monotonic()
            if stable_gesture is None:
                last_action = None
            elif (
                stable_gesture != last_action
                and now - last_command_time >= COMMAND_COOLDOWN_SECONDS
            ):
                execute_gesture(dog, stable_gesture)
                last_action = stable_gesture
                last_command_time = time.monotonic()

            cv2.imshow("PiDog Gesture Controller", frame)
            if cv2.waitKey(1) & 0xFF == ord("q"):
                break

    except KeyboardInterrupt:
        print("\nInterrupted by user.")
    finally:
        if camera is not None:
            camera.release()
        cv2.destroyAllWindows()
        if detector is not None:
            detector.close()
        try:
            dog.body_stop()
        except Exception:
            pass
        dog.close()
        print("PiDog controller shut down.")


if __name__ == "__main__":
    main()
