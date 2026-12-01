import speech_recognition as sr
import webbrowser
import pyttsx3
import musicLibrary
import time


engine = pyttsx3.init()
voices = engine.getProperty('voices')
engine.setProperty('voice', voices[0].id)

def speak(text):
    engine.say(text)
    engine.runAndWait()

def processCommand(c):
    if "open google" in c.lower():
        webbrowser.open("https://google.com")
    elif "open facebook" in c.lower():
        webbrowser.open("https://facebook.com")
    elif "open youtube" in c.lower():
        webbrowser.open("https://youtube.com")
    elif "open linkedin" in c.lower():
        webbrowser.open("https://linkedin.com")
    elif c.lower().startswith("play"):
        song = c.lower().split(" ")[1]
        link = musicLibrary.music[song]
        webbrowser.open(link)
    elif "news" in c.lower():
        speak("Good to hear you")

if __name__ == "__main__":
    speak("Initializing Jarvis")

    r = sr.Recognizer()
    wake_detected = False

while True:
    try:
        with sr.Microphone() as source:
            print("Listening for wake word...")
            r.adjust_for_ambient_noise(source, duration=0.5)
            audio = r.listen(source, timeout=5, phrase_time_limit=2)

        words = r.recognize_google(audio)
        print("Heard:", words)

        if words.upper() == "JARVIS":
            time.sleep(0.3)   # REQUIRED on many systems
            speak("Yes")
            speak("Yes")


    except:
        pass

    if wake_detected:
        speak("Yes")
        wake_detected = False

        with sr.Microphone() as source:
            print("Jarvis active")
            audio = r.listen(source)

        command = r.recognize_google(audio)
        processCommand(command)

