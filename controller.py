import cv2
import mediapipe as mp
import time
from threading import Thread
from keys import PressKey, ReleaseKey, FIRE_UP, FIRE_LEFT, FIRE_RIGHT, WATER_UP, WATER_LEFT, WATER_RIGHT

# ---------------- SETTINGS ----------------
CAM_WIDTH, CAM_HEIGHT = 640, 480
FRAME_SKIP = 2  # process every N frames

time.sleep(2.0)  # focus game window

# ---------------- GLOBALS ----------------
current_gestures = {"Left": "idle", "Right": "idle"}
current_pressed = {"Left": None, "Right": None}  # track which key is currently held

# ---------------- KEY THREAD ----------------
def key_thread():
    while True:
        for hand, gesture in current_gestures.items():
            key = None
            if hand == "Right":  #watergirl
                if gesture == "jump":
                    key = FIRE_UP
                elif gesture == "left":
                    key = FIRE_LEFT
                elif gesture == "right":
                    key = FIRE_RIGHT
            elif hand == "Left":  #fireboy
                if gesture == "jump":
                    key = WATER_UP
                elif gesture == "left":
                    key = WATER_LEFT
                elif gesture == "right":
                    key = WATER_RIGHT

            # ---------------- HOLDING KEYS ----------------
            if key != current_pressed[hand]:
                # release old key if any
                if current_pressed[hand] is not None:
                    ReleaseKey(current_pressed[hand])
                # press new key if not idle
                if key is not None:
                    PressKey(key)
                current_pressed[hand] = key

        time.sleep(0.01)  # reduce CPU usage

# Start key thread
Thread(target=key_thread, daemon=True).start()

# ----------------  SETUP ----------------
mp_hands = mp.solutions.hands
mp_draw = mp.solutions.drawing_utils

def detect_gesture(lmList):
    if len(lmList) == 0:
        return "idle"

    index_tip_x = lmList[8][1]
    index_pip_x = lmList[6][1]
    x_diff = index_tip_x - index_pip_x

    middle_tip_y = lmList[12][2]
    middle_pip_y = lmList[10][2]
    y_diff = middle_pip_y - middle_tip_y

    threshold_x = 20
    threshold_y = 20

    if y_diff > threshold_y:
        return "jump"
    elif x_diff < -threshold_x:
        return "left"
    elif x_diff > threshold_x:
        return "right"
    else:
        return "idle"

# ---------------- MAIN LOOP ----------------
cap = cv2.VideoCapture(0)
cap.set(3, CAM_WIDTH)
cap.set(4, CAM_HEIGHT)
frame_count = 0

with mp_hands.Hands(min_detection_confidence=0.5, min_tracking_confidence=0.5) as hands:
    while True:
        ret, frame = cap.read()
        if not ret:
            break

        frame = cv2.flip(frame, 1)
        frame_count += 1

        if frame_count % FRAME_SKIP != 0:
            cv2.imshow("Controller", frame)
            if cv2.waitKey(1) & 0xFF == 27:
                break
            continue

        rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        frame.flags.writeable = False
        results = hands.process(rgb)
        frame.flags.writeable = True

        if results.multi_hand_landmarks:
            for hand_landmarks, handedness in zip(results.multi_hand_landmarks, results.multi_handedness):
                label = handedness.classification[0].label  # to classify if 'Left' or 'Right'
                h, w, c = frame.shape
                lmList = [[id, int(lm.x*w), int(lm.y*h)] for id, lm in enumerate(hand_landmarks.landmark)]
                mp_draw.draw_landmarks(frame, hand_landmarks, mp_hands.HAND_CONNECTIONS)

                gesture = detect_gesture(lmList)
                current_gestures[label] = gesture
                cv2.putText(frame, f"{label}: {gesture}", (10, 50 if label=="Left" else 80),
                            cv2.FONT_HERSHEY_SIMPLEX, 1, (0,255,0), 2)
        else:
            current_gestures["Left"] = "idle"
            current_gestures["Right"] = "idle"

        cv2.imshow("Controller", frame)
        if cv2.waitKey(1) & 0xFF == 27:
            break

cap.release()
cv2.destroyAllWindows()
