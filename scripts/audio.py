import pygame, json

pygame.mixer.init(buffer=256)

CFG = json.load(open("config.json"))
sounds = {
    f: pygame.mixer.Sound(c["audio"]) for f, c in CFG.items() if isinstance(c, dict)
}

active = None


def play_hold(f):
    global active
    if active == f:
        return
    stop_hold()
    sounds[f].play(loops=-1)
    active = f


def stop_hold():
    global active
    if active:
        sounds[active].stop()
        active = None


def play_one_shot(f):
    sounds[f].play()
