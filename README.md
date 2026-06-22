# jiggle

A tiny macOS mouse jiggler. Moves the cursor 1px and back every `INTERVAL` seconds to keep the machine awake.

## Requirements

- macOS (uses Quartz CoreGraphics)
- Python 3 with `pyobjc-framework-Quartz`

```sh
python3 -m venv .venv
source .venv/bin/activate
pip install pyobjc-framework-Quartz
```

## Usage

```sh
python3 jiggle.py
```

Adjust `INTERVAL` at the top of the script to change the cadence. Ctrl-C to stop.

> Note: the shebang on line 1 points at a local venv path. Either run via `python3 jiggle.py` as above or edit the shebang to your own interpreter.
