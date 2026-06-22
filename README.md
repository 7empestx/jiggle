# jiggle

Keep your Mac awake. Holds an IOKit power assertion (the same mechanism Apple's
`caffeinate` uses) so the machine won't idle-sleep, and also jiggles the cursor
1px every `INTERVAL` seconds as a visible heartbeat that it's still running.

## Requirements

- macOS
- Python 3 with `pyobjc-framework-Quartz` (needed for the cursor jiggle)

The power assertion is called via `ctypes` into IOKit (no dependency), but the
cursor move uses Quartz, so set up a venv:

```sh
python3 -m venv ~/.jiggle-venv
~/.jiggle-venv/bin/pip install pyobjc-framework-Quartz
```

The shebang points at `~/.jiggle-venv`, so once that exists you can run the
script directly.

## Usage

```sh
~/.jiggle-venv/bin/python3 jiggle.py
# or, if executable and the venv shebang resolves:
./jiggle.py
```

Holds the assertion and jiggles until Ctrl-C, then releases cleanly. Change
`INTERVAL` at the top of the script to adjust the jiggle cadence.

By default it blocks display sleep (which keeps the system awake too). To let the
screen turn off but keep the system running, change `ASSERTION_TYPE` to
`"PreventUserIdleSystemSleep"`.

## Verify it's working

```sh
pmset -g assertions | grep jiggle
```

You'll see the named assertion while the script runs, and it disappears once you stop it.
