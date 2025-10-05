
import pywhatkit
from wikipedia import *
from pywikihow import RandomHowTo, search_wikihow
import os
import speech_recognition as sr
import webbrowser as web
import bs4
import pyttsx3
from time import sleep
import requests

engine = pyttsx3.init('sapi5')
voices = engine.getProperty('voices')
engine.setProperty('voices',voices[0].id)

def Speak(audio):
    print(" ")
    print(f": {audio}")
    engine.say(audio)
    engine.runAndWait()
    print(" ")

def TakeCommand():
    while True:

        File = open("E:\\jarvismain\\Body\\SpeechRecognition.txt","r")
        Data = File.read()
        File.close()
        FileHistory = open("E:\\jarvismain\\datahistory.txt","r")
        DataHistory = FileHistory.read()
        FileHistory.close()
        if str(Data)==str(DataHistory):
                time.sleep(0.5)
                pass

        else:
            Query = Data
            print(f"user said:{Query}")    
            FileHistory = open("E:\\jarvismain\\datahistory.txt","w")
            FileHistory.write(Data)
            FileHistory.close()
            return Query.lower()

#def TakeCommand():

    #r = sr.Recognizer()

    #with sr.Microphone() as source:

        #print(": Listening....")

        #r.pause_threshold = 1

        #audio = r.listen(source)


    #try:

        #print(": Recognizing...")

        #query = r.recognize_google(audio,language='en-in')

       # print(f": Your Command : {query}\n")

    #except:
        #return ""

    return query.lower()

def GoogleSearch(term):
    Query = str(term)

    
    if 'how to' in Query:
        Query=Query.replace("google","")
        Query=Query.replace("on","")
        Query=Query.replace("search","")

        how_to_func = search_wikihow(query=Query,max_results=1)

        assert len(how_to_func) == 1

        Speak(how_to_func[0].summary)

    else:

        Query=Query.replace("google","")
        Query=Query.replace("on","")
        Query=Query.replace("search","")


        search = summary(Query,2)

        Speak(f": According To Your Search : {search}")

def YouTubeSearch(term):
    result = "https://www.youtube.com/results?search_query=" + term
    web.open(result)
    Speak("This Is What I Found For Your Search .")
    pywhatkit.playonyt(term)
    Speak("This May Also Help You Sir .")

def Alarm(query):

    TimeHere=  open('E:\\jarvismain\\Data.txt','a')
    TimeHere.write(query)
    TimeHere.close()
    os.startfile("E:\\jarvismain\\DataBase\\ExtraPro\\Alarm.py")

def DownloadYouTube():
    from pytube import YouTube
    from pyautogui import click
    from pyautogui import hotkey
    import pyperclip
    from time import sleep

    sleep(2)
    click(x=827, y=69)
    hotkey('ctrl','c')
    value = pyperclip.paste()
    Link = str(value)

    def Download(link):


        url = YouTube(link)


        video = url.streams.first()


        video.download('E:\\jarvismain\\DataBase\\youtube\\')


    Download(Link)


    Speak("Done Sir , I Have Downloaded The Video .")

    Speak("You Can Go And Check It Out.")


    os.startfile('E:\\jarvismain\\DataBase\\youtube\\')

def SpeedTest():

    os.startfile("E:\\Y O U T U B E\\J A R V I S  S E R I E S\\H O W  T O  M A K E  J A R V I S\\DataBase\\Gui Programs\\SpeedTestGui.py")

def DateConverter(Query):

    Date = Query.replace(" and ","-")
    Date = Date.replace(" and ","-")
    Date = Date.replace("and","-")
    Date = Date.replace("and","-")
    Date = Date.replace(" ","")

    return str(Date)

def openyoutube():
     Speak("opening youtube")
     result = "https://www.youtube.com/"
     web.open(result)