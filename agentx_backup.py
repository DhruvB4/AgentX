import speech_recognition as sr
import pyttsx3
import ollama
import subprocess
import os
import webbrowser
from datetime import datetime

# -------------------------
# SPEAK
# -------------------------
def speak(text):
    print(f"\nAgent X: {text}")

    try:
        engine = pyttsx3.init()
        engine.setProperty("rate", 170)
        engine.say(str(text))
        engine.runAndWait()
        engine.stop()
    except Exception as e:
        print("Speech Error:", e)

# -------------------------
# LISTEN
# -------------------------
def listen():
    r = sr.Recognizer()

    with sr.Microphone() as source:
        print("\nListening...")
        r.adjust_for_ambient_noise(source, duration=0.5)
        audio = r.listen(source)

    return r.recognize_google(audio).lower()

# -------------------------
# FILE SEARCH
# -------------------------
def find_file(filename):

    search_locations = [
        os.path.expanduser("~/Downloads"),
        os.path.expanduser("~/Documents"),
        os.path.expanduser("~/Desktop")
    ]

    for location in search_locations:

        for root, dirs, files in os.walk(location):

            for file in files:

                if filename.lower() in file.lower():
                    return os.path.join(root, file)

    return None

# -------------------------
# AI RESPONSE
# -------------------------
def ask_ai(prompt):

    response = ollama.chat(
        model="qwen2.5-coder:7b",
        messages=[
            {
                "role": "system",
                "content": """
You are Agent X.

You are a helpful desktop voice assistant.

Keep answers short.
Maximum 2 sentences.
"""
            },
            {
                "role": "user",
                "content": prompt
            }
        ]
    )

    answer = response["message"]["content"]

    answer = (
        answer.replace("*", "")
        .replace("#", "")
        .replace("```", "")
        .strip()
    )

    return answer

# -------------------------
# STARTUP
# -------------------------
speak("Agent X is online")

# -------------------------
# MAIN LOOP
# -------------------------
while True:

    try:

        command = listen()

        print("\nYou:", command)

        # STOP
        if "exit" in command or "shut up" in command:
            speak("Goodbye Dhruv")
            break

        # CHROME
        elif "open chrome" in command:

            speak("Opening Chrome")

            subprocess.Popen(
                r"C:\Program Files\Google\Chrome\Application\chrome.exe"
            )

        # WHATSAPP
        elif "open whatsapp" in command:

            speak("Opening WhatsApp")

            os.system("start whatsapp:")

        # VS CODE
        elif "open vs code" in command:

            speak("Opening Visual Studio Code")

            os.system("code")

        # DOWNLOADS
        elif "open downloads" in command:

            speak("Opening Downloads")

            os.startfile(
                os.path.join(
                    os.path.expanduser("~"),
                    "Downloads"
                )
            )

        # TIME
        elif "time" in command:

            current_time = datetime.now().strftime("%I:%M %p")

            speak(f"The time is {current_time}")
        # DATE
        elif "date" in command or "today's date" in command:

            current_date = datetime.now().strftime("%d %B %Y")

            speak(f"Today's date is {current_date}")

        # GOOGLE SEARCH
        elif "search google for" in command:

            query = command.replace(
                "search google for",
                ""
            ).strip()

            speak(f"Searching for {query}")

            webbrowser.open(
                f"https://www.google.com/search?q={query}"
            )


        # -------------------------
        # APP LAUNCHER
        # -------------------------
        elif "open notepad" in command:
            speak("Opening Notepad")
            subprocess.Popen("notepad.exe")

        elif "open calculator" in command:
            speak("Opening Calculator")
            subprocess.Popen("calc.exe")

        elif "open paint" in command:
            speak("Opening Paint")
            subprocess.Popen("mspaint.exe")

        elif "open task manager" in command:
            speak("Opening Task Manager")
            subprocess.Popen("taskmgr.exe")

        elif "open powershell" in command:
            speak("Opening PowerShell")
            subprocess.Popen("powershell.exe")

        elif "open settings" in command:
            speak("Opening Settings")
            os.system("start ms-settings:")

        elif "open clock" in command:
            speak("Opening Clock")
            os.system("start ms-clock:")

        elif "open camera" in command:
            speak("Opening Camera")
            os.system("start microsoft.windows.camera:")

        elif "open photos" in command:
            speak("Opening Photos")
            os.system("start ms-photos:")

        
        # AI CHAT
        else:

            answer = ask_ai(command)

            print("\nAgent X:", answer)

            # Keep speech short
            speak(answer[:150])

    except sr.UnknownValueError:
        print("Could not understand")

    except Exception as e:
        print("Error:", e)