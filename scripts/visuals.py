import cv2, mediapipe as mp

_draw = mp.solutions.drawing_utils
_conn = mp.solutions.hands.HAND_CONNECTIONS


def draw_hand(frame, hand):
    _draw.draw_landmarks(frame, hand, _conn)


def draw_label(frame, text):
    cv2.putText(frame, text, (20, 40), cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 0), 2)
