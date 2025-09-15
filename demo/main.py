import threading
import tkinter as tk
import speech_recognition as sr
import requests
import os
import time
from pathlib import Path
from dotenv import load_dotenv
from PIL import Image, ImageTk


recognizer = sr.Recognizer()
# mic = sr.Microphone()

# Tune up the listening recognizer
recognizer.pause_threshold = 2
# recognizer.energy_threshold = 300
# recognizer.phrase_threshold = 0.3
# recognizer.non_speaking_duration = 0.5

# Load credentials
load_dotenv()
OPENAI_API_KEY = os.getenv('OPENAI_API_KEY')

# Images' path
base_dir = Path(__file__).resolve().parent
image1_path = os.path.join(base_dir, 'images', 'laptop_1.jpg')
print(image1_path)

# Global variable to control listening state
listening = False

# def listen_and_trigger():
#     global listening
#     while listening:
#         with sr.Microphone() as source:
#             print('Listening...')
#             try: 
#                 audio = recognizer.listen(source)
#                 text = recognizer.recognize_google(audio, language='fa-IR')
#                 print(f'Heard: {text}')
#                 # Add webhook here or send a request to OpenAI for now (demo)
#             except Exception as e:
#                 print(f'Error: {e}')


def listen_and_trigger():
    global listening
    with sr.Microphone() as source:
        while listening:
            print("Listening...")
            try:
                audio = recognizer.listen(source)
                text = recognizer.recognize_google(audio, language="fa-IR")
                print("Heard:", text)
                # requests.post("http://localhost:5678/webhook/myhook", json={"speech": text})
            except sr.UnknownValueError:
                print("Could not understand audio")
            except Exception as e:
                print("Error:", e)
            time.sleep(0.5)

        
def start_listening():
    global listening
    if not listening:
        listening = True
        status_label.config(text='Status: Listening...')
        image_label.pack_forget()
        t = threading.Thread(target=listen_and_trigger, daemon=True)
        t.start()

def stop_listening():
    global listening
    listening = False
    # print('Stopped listening')
    status_label.config(text='Status: Idle')
    image_label.pack(pady=10)


# GUI
root = tk.Tk()
root.title('Voice Assistant')

status_label = tk.Label(root, text='Status: Idle')
status_label.pack(pady=5)   # pady: y padding

# idle_image = tk.PhotoImage(file=image1_path)
pil_image = Image.open(image1_path)
idle_image = ImageTk.PhotoImage(pil_image)
image_label = tk.Label(root, image=idle_image)
image_label.pack(pady=10)

tk.Button(root, text='Start', command=start_listening).pack(pady=5)
tk.Button(root, text='Stop', command=stop_listening).pack(pady=5)

root.mainloop()