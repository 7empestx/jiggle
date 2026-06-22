# jiggle

Keep your Mac awake. Holds an IOKit power assertion (the same mechanism Apple's
`caffeinate` uses) so the machine won't idle-sleep, until you stop it.

## Requirements

- macOS
- Python 3 (system `python3` is fine; no third-party packages)

It calls the IOKit framework directly via `ctypes`, so there's nothing to install.

## Usage

```sh
python3 jiggle.py
```

Holds the assertion until Ctrl-C, then releases it cleanly.

By default it blocks display sleep (which keeps the system awake too). To let the
screen turn off but keep the system running, change `ASSERTION_TYPE` near the top
of the script to `"PreventUserIdleSystemSleep"`.

## Verify it's working

```sh
pmset -g assertions | grep jiggle
```

You'll see the named assertion while the script runs, and it disappears once you stop it.
