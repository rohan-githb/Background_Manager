import ctypes
import os 
def backgrnd_manager(image_path):
    abs_path = os.path.abspath(image_path)
    ctypes.windll.user32.SystemParametersInfoW(20,0,image_path,3)



