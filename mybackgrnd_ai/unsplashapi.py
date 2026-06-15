import os
import urllib.request
import json
import requests
from dotenv import load_dotenv

load_dotenv()
def get_image_url(theme):
    url = f"https://api.unsplash.com/search/photos"
    params={
            "query": theme,
            "orientation":"landscape",
            "client_id": os.environ.get("UNSPLASH_KEY")
        }
    print(repr(os.environ.get("UNSPLASH_KEY")))
    response = requests.get(url, params=params)
    data = response.json()
    print
    return data["urls"]["regular"]

def download_image(image_url):
    save_path = os.path.join(os.environ["TEMP"], "wallpaper.jpg")
    urllib.request.urlretrieve(image_url, save_path)
    return save_path

download_image

