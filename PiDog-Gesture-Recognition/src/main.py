#!/usr/bin/env python3
"""
PiDog V2 gesture controller using Picamera2 + MediaPipe Tasks.

Run from ~/pidog_gesture with gesture_env activated:
    python gesture_control_picamera.py

Gestures:
  Open palm  -> stop queued body motion
  Thumbs up  -> wag tail
  Fist       -> sit
  1 finger   -> stand
  2 fingers  -> one short forward step
  3 fingers  -> one short backward step

Keep the robot on a clear, flat surface and supervise it. A camera gesture
is NOT a safety-rated emergency stop; keep the physical power switch reachable.
"""

import time
from collections import deque

import cv2
import mediapipe as mp
from picamera2 import Picamera2
from pidog import Pidog

MODEL_PATH = "models/hand_landmarker.task"
WIDTH, HEIGHT = 640, 480
STABLE_FRAMES = 4
COOLDOWN = 1.5
MOVE_SPEED = 15


def recognize_gesture(hand):
    # MediaPipe normalized landmarks; assumes palm faces camera.
    index_up = hand[8].y < hand[6].y
    middle_up = hand[12].y < hand[10].y
    ring_up = hand[16].y < hand[14].y
    pinky_up = hand[20].y < hand[18].y
    fingers = [index_up, middle_up, ring_up, pinky_up]

    if all(fingers):
        return "STOP"

    if not any(fingers):
        # Thumb tip higher than thumb IP: thumbs-up; otherwise fist.
        if hand[4].y < hand[3].y - 0.04:
            return "HAPPY"
        return "SIT"

    if fingers == [True, False, False, False]:
        return "STAND"
    if fingers == [True, True, False, False]:
        return "FORWARD"
    if fingers == [True, True, True, False]:
        return "BACKWARD"
    return None


def act(dog, gesture):
    print("Recognized:", gesture, flush=True)
    if gesture == "STOP":
        dog.body_stop()
        return
    if gesture == "HAPPY":
        dog.do_action("wag_tail", step_count=2, speed=30)
    elif gesture == "SIT":
        dog.do_action("sit", speed=20)
    elif gesture == "STAND":
        dog.do_action("stand", speed=20)
    elif gesture == "FORWARD":
        dog.do_action("forward", step_count=1, speed=MOVE_SPEED)
    elif gesture == "BACKWARD":
        dog.do_action("backward", step_count=1, speed=MOVE_SPEED)
    dog.wait_all_done()


def main():
    dog = None
    camera = None
    detector = None

    try:
        print("Starting PiDog...", flush=True)
        dog = Pidog()

        print("Starting Raspberry Pi camera...", flush=True)
        camera = Picamera2()
        config = camera.create_video_configuration(
            main={"size": (WIDTH, HEIGHT), "format": "RGB888"}
        )
        camera.configure(config)
        camera.start()
        time.sleep(1.0)

        print("Loading hand model...", flush=True)
        base = mp.tasks.BaseOptions(model_asset_path=MODEL_PATH)
        options = mp.tasks.vision.HandLandmarkerOptions(
            base_options=base,
            running_mode=mp.tasks.vision.RunningMode.VIDEO,
            num_hands=1,
            min_hand_detection_confidence=0.55,
            min_hand_presence_confidence=0.55,
            min_tracking_confidence=0.55,
        )
        detector = mp.tasks.vision.HandLandmarker.create_from_options(options)

        history = deque(maxlen=STABLE_FRAMES)
        last_sent = None
        last_time = 0.0

        print("\nGESTURE CONTROLLER READY", flush=True)
        print("Show one hand. Hold each gesture briefly. Press Q in the preview to quit.", flush=True)

        while True:
            # Picamera2 RGB888 gives an RGB image for MediaPipe.
            rgb = camera.capture_array()
            rgb = cv2.flip(rgb, 1)
            mp_image = mp.Image(image_format=mp.ImageFormat.SRGB, data=rgb)
            timestamp = time.monotonic_ns() // 1_000_000
            result = detector.detect_for_video(mp_image, timestamp)

            gesture = None
            display = cv2.cvtColor(rgb, cv2.COLOR_RGB2BGR)

            if result.hand_landmarks:
                hand = result.hand_landmarks[0]
                gesture = recognize_gesture(hand)
                h, w = display.shape[:2]
                for p in hand:
                    cv2.circle(display, (int(p.x * w), int(p.y * h)), 4, (0, 255, 0), -1)

            history.append(gesture)
            stable = None
            if len(history) == STABLE_FRAMES and history[0] is not None:
                if all(x == history[0] for x in history):
                    stable = history[0]

            label = stable or "Show / hold a gesture"
            cv2.putText(display, f"GESTURE: {label}", (12, 32),
                        cv2.FONT_HERSHEY_SIMPLEX, 0.65, (0, 255, 0), 2)
            cv2.putText(display, "Q = QUIT", (12, 62),
                        cv2.FONT_HERSHEY_SIMPLEX, 0.55, (255, 255, 255), 2)
            cv2.imshow("PiDog Gesture Controller", display)

            now = time.monotonic()
            if stable is None:
                last_sent = None
            elif stable != last_sent and now - last_time >= COOLDOWN:
                act(dog, stable)
                last_sent = stable
                last_time = time.monotonic()

            if cv2.waitKey(1) & 0xFF == ord("q"):
                break

    except KeyboardInterrupt:
        print("\nStopped by user.", flush=True)
    except Exception as exc:
        print(f"\nERROR: {type(exc).__name__}: {exc}", flush=True)
        raise
    finally:
        if detector is not None:
            detector.close()
        if camera is not None:
            try:
                camera.stop()
                camera.close()
            except Exception:
                pass
        cv2.destroyAllWindows()
        if dog is not None:
            try:
                dog.body_stop()
                dog.close()
            except Exception:
                pass
        print("Controller closed.", flush=True)


if __name__ == "__main__":
    main()
