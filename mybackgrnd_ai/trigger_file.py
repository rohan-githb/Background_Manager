import keyboard
import importlib
import threading
import walllpapermaster_01


trigger_event = threading.Event()

def on_hotkeys():
    #wallpaper changer triggered
    trigger_event.set()
    print("flag")


keyboard.add_hotkey("alt+shift+B",on_hotkeys)

while True:
    trigger_event.wait()
    trigger_event.clear()
    walllpapermaster_01.change_wallpaper()


