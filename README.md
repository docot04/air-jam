# AirJam: Gesture controlled music engine

AirJam lets you trigger chords and percussion sounds using finger gestures. It uses realtime hand tracking and plays custom WAV samples with very low latency.

## Setup

1. Create a virtual environment (optional) and install dependencies
2. Run the program from the project root: `python scripts/main.py`
3. ESC to quit.

## Customization

All settings live in `config.json`. Each finger has:

- `audio`: path to a `.wav` file
- `name`: text shown on screen
- `mode`: `"hold"` (loop) or `"oneshot"`
- `priority`: higher number wins if multiple fingers are up

Additionally, change `camera_index` in `config.json` to select the camera to be used

To use your own sounds, drop `.wav` files into the `samples/` folder, update the paths in `config.json` and restart the program
