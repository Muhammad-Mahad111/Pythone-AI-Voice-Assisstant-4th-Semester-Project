import tkinter as tk
from tkinter.scrolledtext import ScrolledText
import speech_recognition as sr
import pyttsx3
import webbrowser
import subprocess
import os
import threading
from datetime import datetime
import sys

# & ".\.venv\Scripts\python.exe" ".\Main.py"
print("PYTHON =", sys.executable)
# -----------------------------
# Voice Engine
# -----------------------------
engine = pyttsx3.init()
engine.setProperty("rate", 170)
engine.setProperty("volume", 1.0)

running = False

# -----------------------------
# GUI Log
# -----------------------------
def log(message):
    try:
        chat_box.insert(tk.END, message + "\n")
        chat_box.see(tk.END)
    except:
        pass

# -----------------------------
# Speak
# -----------------------------
def speak(text):

    log("Assistant: " + text)

    def _speak():
        try:
            engine.say(text)
            engine.runAndWait()
        except Exception as e:
            log(str(e))

    threading.Thread(
        target=_speak,
        daemon=True
    ).start()

# -----------------------------
# Listen
# -----------------------------
recognizer = sr.Recognizer()
recognizer.energy_threshold = 300
recognizer.dynamic_energy_threshold = True
recognizer.pause_threshold = 1

# mic = sr.Microphone(device_index=17)

def listen():

    try:

        with sr.Microphone() as source:

            log("Listening...")

            recognizer.adjust_for_ambient_noise(
                source,
                duration=1
            )

            audio = recognizer.listen(
                source,
                timeout=10,
                phrase_time_limit=5
            )

        command = recognizer.recognize_google(
            audio,
            language="en-US"
        )

        command = command.lower()

        log("You: " + command)

        return command

    except sr.UnknownValueError:
        log("Samajh nahi aaya")
        return ""

    except Exception:
        import traceback
        log(traceback.format_exc())
        return ""

# -----------------------------
# Open VS Code
# -----------------------------
def open_vscode():
    paths = [
        r"C:\Users\%USERNAME%\AppData\Local\Programs\Microsoft VS Code\Code.exe",
        r"C:\Program Files\Microsoft VS Code\Code.exe"
    ]

    for p in paths:
        p = os.path.expandvars(p)
        if os.path.exists(p):
            subprocess.Popen(p)
            return True

    return False

# -----------------------------
# Commands
# -----------------------------
def execute(command):

    if "google" in command:
        webbrowser.open("https://google.com")
        speak("Google khol raha hoon")

    elif "youtube" in command:
        webbrowser.open("https://youtube.com")
        speak("YouTube khol raha hoon")

    elif "gmail" in command:
        webbrowser.open("https://mail.google.com")
        speak("Opening Gmail")

    elif "calculator" in command:
        subprocess.Popen("calc.exe")
        speak("Calculator khol raha hoon")

    elif "notepad" in command:
        subprocess.Popen("notepad.exe")
        speak("Notepad khol raha hoon")

    elif "vs code" in command:
        if open_vscode():
            speak("VS Code khol raha hoon")
        else:
            speak("VS Code nahi mila")

    elif "time batao" in command:
        speak("Abhi waqt hai " +
          datetime.now().strftime("%I:%M %p"))

    elif "date batao" in command:
        speak("Aaj ki tareekh hai " +
          datetime.now().strftime("%d %B %Y"))

    elif "file banao" in command:

        desktop = os.path.join(
            os.path.expanduser("~"),
            "Desktop"
        )

        path = os.path.join(
            desktop,
            "NewFile.txt"
        )

        open(path, "w").close()

        speak("Desktop par file bana di")
    elif "paint kholo" in command:
        subprocess.Popen("mspaint.exe")
        speak("Paint khol raha hoon")

    elif "cmd kholo" in command:
        subprocess.Popen("cmd.exe")
        speak("Command prompt khol raha hoon")

    elif "explorer kholo" in command:
        subprocess.Popen("explorer.exe")
        speak("File explorer khol raha hoon")

    elif "desktop kholo" in command:
        desktop = os.path.join(os.path.expanduser("~"), "Desktop")
        os.startfile(desktop)
        speak("Desktop khol raha hoon")
    

    elif "folder banao" in command:

        desktop = os.path.join(
            os.path.expanduser("~"),
            "Desktop"
        )

        folder = os.path.join(
            desktop,
            "NewFolder"
        )

        os.makedirs(folder, exist_ok=True)

        speak("Desktop par folder bana diya")

    elif "shutdown" in command:
        speak("Computer shutdown kar raha hoon")
        os.system("shutdown /s /t 10")

    elif "restart" in command:
        speak("Computer restart kar raha hoon")
        os.system("shutdown /r /t 10")

    elif "band ho jao" in command:
        speak("Allah Hafiz")
        stop_assistant()

    else:
        speak("Command samajh nahi aayi")

# -----------------------------
# Assistant Loop
# -----------------------------
def assistant_loop():

    speak("Assistant started")

    while running:

        try:

            command = listen()

            if command:
                execute(command)

        except Exception:
            import traceback
            log(traceback.format_exc())

# -----------------------------
# Start
# -----------------------------
def start_assistant():
    global running

    if running:
        return

    running = True

    threading.Thread(
        target=assistant_loop,
        daemon=True
    ).start()

# -----------------------------
# Stop
# -----------------------------
def stop_assistant():
    global running
    running = False
    log("Assistant Stopped")

# -----------------------------
# GUI
# -----------------------------
root = tk.Tk()
root.title("AI Voice Assistant")
root.geometry("700x500")

chat_box = ScrolledText(root, font=("Arial", 12))
chat_box.pack(fill="both", expand=True, padx=10, pady=10)

frame = tk.Frame(root)
frame.pack(pady=10)

start_btn = tk.Button(
    frame,
    text="START",
    width=15,
    command=start_assistant
)

start_btn.pack(side="left", padx=10)

stop_btn = tk.Button(
    frame,
    text="STOP",
    width=15,
    command=stop_assistant
)

stop_btn.pack(side="left", padx=10)

root.mainloop()