
import speech_recognition as sr   #convert voive to text
import datetime # gives date and time
import webbrowser
import os
import pygame
from gtts import gTTS
import os
import uuid
def speak(text):
    filename = f"voice_{uuid.uuid4().hex}.mp3"

    tts = gTTS(text=text, lang='en')
    tts.save(filename)
    pygame.mixer.init()
    pygame.mixer.music.load(filename)
    pygame.mixer.music.play()
    while pygame.mixer.music.get_busy():
        pass
   # os.remove(filename)
def listen():
    r = sr.Recognizer()
    with sr.Microphone() as source:
        print("Listening...")
        audio = r.listen(source)
    try:
        command = r.recognize_google(audio)  # convert voice to text
        print(command)
        return command.lower()  # makes it in lower
    except:
        return ""  # return empty string

while True:
    command = listen()
    print(command)
    if "hello" in command:
        speak("hello")
    elif "time" in command:
        current_time = datetime.datetime.now().strftime("%H:%M")
        speak(f"The time is {current_time}")
    elif "youtube"in command:
        webbrowser.open("https://www.youtube.com/?authuser=0")
        speak("Opening Youtube.com")
    elif "google" in command:
        webbrowser.open(r"C:\Users\LAPTECH\OneDrive\Desktop\Abdul (Muqeet Shah) - Chrome.lnk")
        speak("Opening Google.com")
    elif "search" in command:
        speak("What should I search?")
        query = listen()
        if query:
           webbrowser.open(
            f"https://www.google.com/search?q={query}"
        )
        speak(f"Searching for {query}")
    elif "calculator" in command:
     os.system("calc")
     speak("Opening calculator")
    elif "notepad" in command:
     os.system("notepad")
     speak("Opening notepad")
    elif "exit" in command:
        speak(" Good Bye")
        break
