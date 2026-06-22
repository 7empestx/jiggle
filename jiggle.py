#!/Users/gstarkman/.jiggle-venv/bin/python3
"""Tiny mouse jiggler. Moves the cursor 1px and back every INTERVAL seconds."""
import time
from Quartz.CoreGraphics import (
    CGEventCreateMouseEvent,
    CGEventPost,
    CGEventGetLocation,
    CGEventCreate,
    kCGEventMouseMoved,
    kCGMouseButtonLeft,
    kCGHIDEventTap,
)

INTERVAL = 60  # seconds between jiggles

def current_pos():
    return CGEventGetLocation(CGEventCreate(None))

def move_to(point):
    evt = CGEventCreateMouseEvent(None, kCGEventMouseMoved, point, kCGMouseButtonLeft)
    CGEventPost(kCGHIDEventTap, evt)

def jiggle():
    p = current_pos()
    move_to((p.x + 1, p.y))
    time.sleep(0.05)
    move_to((p.x, p.y))

if __name__ == "__main__":
    print(f"Jiggling every {INTERVAL}s. Ctrl-C to stop.")
    try:
        while True:
            jiggle()
            time.sleep(INTERVAL)
    except KeyboardInterrupt:
        print("\nStopped.")
