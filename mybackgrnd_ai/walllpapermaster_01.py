# COMBINING ALL THE CODES INTO ONE PROGRAM 
#1st we define the hotkey 
import keyboard
import ollama
import os
import urllib.request
import json
import requests
from dotenv import load_dotenv
import ctypes
import tkinter as tk
from tkinter import simpledialog
load_dotenv()




def change_wallpaper():
    def get_mood_popup():
        root = tk.Tk()
        root.withdraw()
        mood = simpledialog.askstring(
            "Wallpaper AI",
            "WHAT KIND OF WALLPAPER DO U WANT TODAY SIR ??"
        )
        root.destroy()
        return mood
    
    def generate_response (prompt):
        try:
            response = ollama.chat(
                model='gemma3:1b',
                messages=[
                    {
                        'role':'system',
                        'content':'You are a helpful assistant whose duty is to take user preference for background according to his mood and change it into a theme. Select a keyword that most accurately describes the user intent. The theme must be simple, not more than 2 words.',   
                    },
                    {
                        'role':'user',
                        'content':prompt
                    },
                    {
                        'role':'system',
                        "content":"""You are a keyword extractor for wallpaper search.
                                                    OUTPUT RULES:
                                                    - Output ONLY 2 words
                                                    - No emoji
                                                    - No questions  
                                                    - No explanations
                                                    - No punctuation
                                                    - Just the 2 word theme, nothing else

                                                    INPUT: nature
                                                    OUTPUT: lush forest

                                                    INPUT: sad
                                                    OUTPUT: rainy window

                                                    INPUT: energetic
                                                    OUTPUT: neon city

                                                    INPUT: calm
                                                    OUTPUT: misty lake

                                                    Follow this exact pattern. Only output 2 words."""
                    }
                ]
            )
            return response['message']['content']
        except Exception as e:
            return f"Error could ge the LLM \n {e}"
    ai_response = generate_response(get_mood_popup())
    #print(ai_response)


    def get_image_url(theme):
        print(theme)
        url = f"https://api.unsplash.com/search/photos"
        params={
                "query": theme,
                "orientation":"landscape",
                "client_id": os.environ.get("UNSPLASH_KEY")
            }
        print("successfull with unsplash")
        response = requests.get(url, params=params)
        data = response.json()
        results = data["results"]
        return results[0]["urls"]["regular"]

    def download_image(image_url):
        save_path = os.path.join(os.environ["TEMP"], "wallpaper.jpg")
        urllib.request.urlretrieve(image_url, save_path)
        return save_path
    
    url = get_image_url(ai_response)
    image_loacation = download_image(url)
    
    def backgrnd_manager(image_path):
        try:
            abs_path = os.path.abspath(image_path)
            ctypes.windll.user32.SystemParametersInfoW(20,0,image_path,3)
            print("WALLPAPER CHANGED SUCCESSFULLY !!")
        except Exception as e:
            return f"COULDNT CHANGE WALLAPER  \n {e}"
    
    backgrnd_manager(image_loacation)
    
if __name__=="__main__":
    change_wallpaper()




    







