#!/usr/bin/env python3
"""Keep this Mac awake by holding an IOKit power assertion.

Same mechanism as Apple's `caffeinate`: register an IOPMAssertion with the
system power manager so it won't idle-sleep. The assertion is held until the
process exits (Ctrl-C), then released. No third-party dependencies; this calls
the IOKit framework directly via ctypes.
"""
import ctypes
import ctypes.util
import signal

# Block display sleep (keeps the system awake too). Swap for
# "PreventUserIdleSystemSleep" to let the screen turn off but keep the system up.
ASSERTION_TYPE = "PreventUserIdleDisplaySleep"
ASSERTION_NAME = "jiggle keeping Mac awake"

kIOReturnSuccess = 0
kIOPMAssertionLevelOn = 255

# --- bind the C frameworks we need -----------------------------------------
iokit = ctypes.cdll.LoadLibrary(ctypes.util.find_library("IOKit"))
cf = ctypes.cdll.LoadLibrary(ctypes.util.find_library("CoreFoundation"))

cf.CFStringCreateWithCString.restype = ctypes.c_void_p
cf.CFStringCreateWithCString.argtypes = [ctypes.c_void_p, ctypes.c_char_p, ctypes.c_uint32]
cf.CFRelease.argtypes = [ctypes.c_void_p]

# IOReturn IOPMAssertionCreateWithName(CFStringRef type, IOPMAssertionLevel,
#                                      CFStringRef name, IOPMAssertionID *out)
iokit.IOPMAssertionCreateWithName.restype = ctypes.c_int
iokit.IOPMAssertionCreateWithName.argtypes = [
    ctypes.c_void_p, ctypes.c_uint32, ctypes.c_void_p, ctypes.POINTER(ctypes.c_uint32)
]
iokit.IOPMAssertionRelease.restype = ctypes.c_int
iokit.IOPMAssertionRelease.argtypes = [ctypes.c_uint32]

kCFStringEncodingUTF8 = 0x08000100

def _cfstr(s):
    return cf.CFStringCreateWithCString(None, s.encode("utf-8"), kCFStringEncodingUTF8)

def main():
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

    print("Holding power assertion. Ctrl-C to stop.")
    try:
        signal.pause()  # sleep forever until a signal arrives
    except KeyboardInterrupt:
        print("\nReleasing.")
    finally:
        iokit.IOPMAssertionRelease(assertion_id)

if __name__ == "__main__":
    main()
