"""
Download dataset finger counting dari Roboflow Universe (public)
"""
import requests
import zipfile
import io
import os
import shutil

# Dataset publik: Finger Counting YOLOv8
# Source: https://universe.roboflow.com/hand-gestures-finger-counting
DATASET_URLS = [
    # Option 1: Hand Gesture Recognition dataset
    "https://universe.roboflow.com/ds/9MnBxLkMi3?key=AbQrFnlBdG",
    # Option 2: Finger counting dataset
    "https://universe.roboflow.com/ds/HGvGTBfzBe?key=sYfE7zO8bV",
]

def download_dataset(url, dest_folder="data_new"):
    print(f"Downloading from: {url}")
    try:
        r = requests.get(url, stream=True, timeout=120)
        print(f"Status: {r.status_code}")
        print(f"Content-Type: {r.headers.get('Content-Type')}")
        
        if r.status_code == 200 and 'zip' in r.headers.get('Content-Type', ''):
            print("Extracting ZIP...")
            z = zipfile.ZipFile(io.BytesIO(r.content))
            z.extractall(dest_folder)
            print(f"Extracted to: {dest_folder}")
            print("Files:", os.listdir(dest_folder))
            return True
        else:
            print(f"Response preview: {r.text[:500]}")
            return False
    except Exception as e:
        print(f"Error: {e}")
        return False

if __name__ == "__main__":
    for url in DATASET_URLS:
        if download_dataset(url):
            break
    else:
        print("Semua URL gagal. Coba cara lain.")
