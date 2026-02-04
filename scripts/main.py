import cv2, json, mediapipe as mp
from audio import play_hold, stop_hold, play_one_shot
from gestures import finger_states
from visuals import draw_hand, draw_label

CFG = json.load(open("config.json"))
CAM = CFG.get("camera_index", 0)

# keep only finger configs
FINGERS = {f: c for f, c in CFG.items() if isinstance(c, dict)}

cap = cv2.VideoCapture(CAM, cv2.CAP_DSHOW)
cap.set(cv2.CAP_PROP_FPS, 60)

hands = mp.solutions.hands.Hands(
    max_num_hands=1, min_detection_confidence=0.7, min_tracking_confidence=0.7
)

prev = {}
label = ""

while True:
    ok, frame = cap.read()
    if not ok:
        break

    frame = cv2.flip(frame, 1)
    res = hands.process(cv2.cvtColor(frame, cv2.COLOR_BGR2RGB))
    label = ""

    if res.multi_hand_landmarks:
        hand = res.multi_hand_landmarks[0]
        draw_hand(frame, hand)
        state = finger_states(hand)

        # ---- HOLD: highest priority wins ----
        holds = [
            (f, c) for f, c in FINGERS.items() if c["mode"] == "hold" and state.get(f)
        ]
        if holds:
            f, c = max(holds, key=lambda x: x[1]["priority"])
            play_hold(f)
            label = c["name"]
        else:
            stop_hold()

        # ---- ONESHOT: trigger on rising edge ----
        for f, c in FINGERS.items():
            if c["mode"] == "oneshot":
                if state.get(f) and not prev.get(f):
                    play_one_shot(f)
                    label = c["name"]

        prev = state.copy()

    draw_label(frame, f"Playing: {label}")
    cv2.imshow("HandJam", frame)

    if cv2.waitKey(1) == 27:
        break

cap.release()
cv2.destroyAllWindows()
