import speech_recognition as sr
import pyttsx3
from datetime import datetime

def speak(text):
    engine = pyttsx3.init()
    engine.say(text)
    engine.runAndWait()

def listen():
    recognizer = sr.Recognizer()
    with sr.Microphone() as source:
        print("Listening...")
        audio = recognizer.listen(source)
    try:
        print("Recognizing...")
        command = recognizer.recognize_sphinx(audio)
        print(f"You said: {command}")
        return command.lower()
    except sr.UnknownValueError:
        print("Sorry, I did not understand that.")
        speak("Sorry, I did not understand that.")
        return ""
    except sr.RequestError as e:
        print(f"Sphinx error; {e}")
        speak("Sorry, there was an error.")
        return ""

def main():
    speak("Hello, I am your offline assistant. How can I help you?")
    while True:
        command = listen()
        if "exit" in command or "quit" in command:
            speak("Goodbye!")
            break
        elif "hello" in command:
            speak("Hello! How can I assist you today?")
        elif "your name" in command:
            speak("I am your offline voice assistant.")
        elif "time" in command:
            now = datetime.now().strftime("%H:%M")
            speak(f"The current time is {now}")
        elif command:
            speak("Sorry, I can't do that yet.")

if __name__ == "__main__":
    main()