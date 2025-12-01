import struct
import threading
from talon import actions, app

# Foot pedal button codes from evtest
BTN_TRIGGER = 288
BTN_THUMB = 289
BTN_THUMB2 = 290
BTN_TOP = 291

PEDAL_BUTTONS = {BTN_TRIGGER, BTN_THUMB, BTN_THUMB2, BTN_TOP}
DEVICE_PATH = "/dev/input/event1"

# Linux input event structure: struct input_event (24 bytes on 64-bit)
# time (16 bytes: tv_sec + tv_usec), type (2 bytes), code (2 bytes), value (4 bytes)
EVENT_FORMAT = "llHHi"
EVENT_SIZE = struct.calcsize(EVENT_FORMAT)

EV_KEY = 1  # Key/button event type

def on_pedal_press():
    """Called when any foot pedal button is pressed"""
    actions.speech.disable()

def on_pedal_release():
    """Called when any foot pedal button is released"""
    actions.speech.enable()

def monitor_pedal():
    """Monitor foot pedal for button presses using raw input events"""
    try:
        with open(DEVICE_PATH, "rb") as f:
            print(f"[FOOT PEDAL] Monitoring {DEVICE_PATH}")
            while True:
                data = f.read(EVENT_SIZE)
                if not data:
                    break
                tv_sec, tv_usec, ev_type, ev_code, ev_value = struct.unpack(EVENT_FORMAT, data)
                if ev_type == EV_KEY and ev_code in PEDAL_BUTTONS:
                    if ev_value == 1:  # Button pressed
                        print(f"[FOOT PEDAL] Button {ev_code} pressed - disabling speech")
                        on_pedal_press()
                    elif ev_value == 0:  # Button released
                        print(f"[FOOT PEDAL] Button {ev_code} released - enabling speech")
                        on_pedal_release()
    except PermissionError:
        print(f"[FOOT PEDAL] Permission denied for {DEVICE_PATH}. Add user to 'input' group.")
    except Exception as e:
        print(f"[FOOT PEDAL] Error: {e}")

def start():
    thread = threading.Thread(target=monitor_pedal, daemon=True)
    thread.start()
    print("[FOOT PEDAL] Started monitoring thread")

app.register("ready", start)
