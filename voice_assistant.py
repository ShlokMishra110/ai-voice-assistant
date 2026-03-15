import speech_recognition as sr
import pyttsx3
import requests
import webbrowser
import os

engine = pyttsx3.init()
recognizer = sr.Recognizer()

def speak(text):
    print("AI:", text)
    engine.say(text)
    engine.runAndWait()


def listen():
    with sr.Microphone() as source:
        print("Listening...")

        recognizer.adjust_for_ambient_noise(source)

        audio = recognizer.listen(source)

        try:
            text = recognizer.recognize_google(audio)
            print("You said:", text)
            return text.lower()

        except:
            print("Could not understand")
            return ""


def ask_ai(question):

    response = requests.post(
        "http://localhost:11434/api/generate",
        json={
            "model": "llama3",
            "prompt": question,
            "stream": False
        }
    )

    return response.json()["response"]


print("Jarvis AI Assistant Started")

while True:

    query = listen()

    if not query:
        continue

    # Wake word check
    if "jarvis" in query:

        command = query.replace("jarvis", "").strip()

        if "open youtube" in command:
            speak("Opening YouTube")
            webbrowser.open("https://youtube.com")

        elif "open google" in command:
            speak("Opening Google")
            webbrowser.open("https://google.com")

        elif "open chrome" in command:
            speak("Opening Chrome")
            os.startfile("C:\\Program Files\\Google\\Chrome\\Application\\chrome.exe")

        elif "exit" in command or "stop" in command:
            speak("Goodbye")
            break

        else:
            answer = ask_ai(command)
            speak(answer)