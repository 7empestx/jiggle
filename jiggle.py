#!/Users/gstarkman/.jiggle-venv/bin/python3
"""Keep this Mac awake: hold an IOKit power assertion AND jiggle the cursor.

The power assertion (same mechanism as Apple's `caffeinate`) is what actually
prevents idle-sleep. The cursor jiggle is a visible heartbeat so you can see at
a glance that it's still running.

The assertion uses IOKit via ctypes (no dependency). The cursor move uses
Quartz/PyObjC, so this runs under the venv at ~/.jiggle-venv (see shebang).
"""
import ctypes
import ctypes.util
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

INTERVAL = 30  # seconds between cursor jiggles

# Block display sleep (keeps the system awake too). Swap for
# "PreventUserIdleSystemSleep" to let the screen turn off but keep the system up.
ASSERTION_TYPE = "PreventUserIdleDisplaySleep"
ASSERTION_NAME = "jiggle keeping Mac awake"

kIOReturnSuccess = 0
kIOPMAssertionLevelOn = 255
kCFStringEncodingUTF8 = 0x08000100

# --- bind the C frameworks for the power assertion --------------------------
iokit = ctypes.cdll.LoadLibrary(ctypes.util.find_library("IOKit"))
cf = ctypes.cdll.LoadLibrary(ctypes.util.find_library("CoreFoundation"))

cf.CFStringCreateWithCString.restype = ctypes.c_void_p
cf.CFStringCreateWithCString.argtypes = [ctypes.c_void_p, ctypes.c_char_p, ctypes.c_uint32]
cf.CFRelease.argtypes = [ctypes.c_void_p]

iokit.IOPMAssertionCreateWithName.restype = ctypes.c_int
iokit.IOPMAssertionCreateWithName.argtypes = [
    ctypes.c_void_p, ctypes.c_uint32, ctypes.c_void_p, ctypes.POINTER(ctypes.c_uint32)
]
iokit.IOPMAssertionRelease.restype = ctypes.c_int
iokit.IOPMAssertionRelease.argtypes = [ctypes.c_uint32]

def _cfstr(s):
    return cf.CFStringCreateWithCString(None, s.encode("utf-8"), kCFStringEncodingUTF8)

def hold_assertion():
    cf_type = _cfstr(ASSERTION_TYPE)
    cf_name = _cfstr(ASSERTION_NAME)
    assertion_id = ctypes.c_uint32(0)
    try:
        result = iokit.IOPMAssertionCreateWithName(
            cf_type, kIOPMAssertionLevelOn, cf_name, ctypes.byref(assertion_id)
        )
    finally:
        cf.CFRelease(cf_type)
        cf.CFRelease(cf_name)
    if result != kIOReturnSuccess:
        raise SystemExit(f"Failed to create power assertion (IOReturn {result})")
    return assertion_id

# --- cursor jiggle ---------------------------------------------------------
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

def main():
    assertion_id = hold_assertion()
    print(f"Holding power assertion and jiggling every {INTERVAL}s. Ctrl-C to stop.")
    try:
        while True:
            jiggle()
            time.sleep(INTERVAL)
    except KeyboardInterrupt:
        print("\nReleasing.")
    finally:
        iokit.IOPMAssertionRelease(assertion_id)

if __name__ == "__main__":
    main()
