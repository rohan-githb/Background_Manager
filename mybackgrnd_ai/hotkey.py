import keyboard


def test():
    print("Hotkeys work!!")
keyboard.add_hotkey("ctrl+shift+w",test)
keyboard.wait("esc")




