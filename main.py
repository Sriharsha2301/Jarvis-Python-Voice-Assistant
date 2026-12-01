import speech_recognition as sr
import webbrowser
import pyttsx3
import musicLibrary
import requests
from openai import OpenAI
from gtts import gTTS
import pygame
import os
import os
from dotenv import load_dotenv

load_dotenv("key.env")

#pip install pocketsphinx

recognizer=sr.Recognizer()
engine=pyttsx3.init('sapi5')
voices=engine.getProperty('voices')
engine.setProperty('voice',voices[0].id)
newsapi=os.getenv("NEWS_API_KEY")

def speak_old(text):
    engine.say(text)
    engine.runAndWait()

def speak(text):
    tts=gTTS(text)
    tts.save('temp.mp3')

    pygame.mixer.init()

    pygame.mixer.music.load('temp.mp3')

    pygame.mixer.music.play()


    while pygame.mixer.music.get_busy():
        pygame.time.Clock().tick(10)

    pygame.mixer.music.unload()
    os.remove("temp.mp3")   



def processCommand(c):
    if "open google" in c.lower():
        webbrowser.open("https://google.com")
    elif "open facebook" in c.lower():
        webbrowser.open("https://facebook.com")
    elif "open youtube" in c.lower():    
        webbrowser.open("https://youtube.com")
    elif "open linkedin" in c.lower():    
        webbrowser.open("https://linkedin.com")
    elif  c.lower().startswith("play"):    
        song=c.lower().split(" ")[1]
        link=musicLibrary.music[song] 
        webbrowser.open(link) 
    elif "news" in c.lower():

        url = requests.get(f"https://newsapi.org/v2/top-headlines?country=us&apiKey=17e0442fd6e848449994f70928751ebc")
      

        if url.status_code==200:
            data = url.json()
            articles=data.get('articles',[])
            # Print the top headlines
            for article in articles:
               
                speak(article['title'])
    else:
        #let openAI handles the request
        pass
       

        

if __name__=="__main__":
    speak("Initializing Jarvis.......")
    #Listen for the wake word "Jarvis"
    while True:
        # obtain audio from the microphone
        r = sr.Recognizer()
        print("Recognising....")

        

        # recognize speech using Sphinx
        try:
            with sr.Microphone() as source:
                print("Listening....")
                audio = r.listen(source,timeout=2,phrase_time_limit=2)
            words=r.recognize_google(audio)
           
            if(words.lower()=="jarvis"):
                speak("Yesss")
                #Listen for command
                with sr.Microphone() as source:
                    print("Jarvis Active....")
                    audio = r.listen(source)
                    command=r.recognize_google(audio)
                processCommand(command)
                speak(command) 
        except Exception as e:
            print("Error; {0}".format(e))




