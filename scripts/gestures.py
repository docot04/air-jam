F = {
    "thumb": (4, 3),
    "index": (8, 6),
    "middle": (12, 10),
    "ring": (16, 14),
    "pinky": (20, 18),
}


def finger_states(hand):
    lm = hand.landmark
    s = {}

    s["thumb"] = lm[4].x > lm[3].x
    for f in ["index", "middle", "ring", "pinky"]:
        tip, pip = F[f]
        s[f] = lm[tip].y < lm[pip].y

    return s
