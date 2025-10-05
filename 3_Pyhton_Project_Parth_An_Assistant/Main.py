from types import coroutine
import pyttsx3
import speech_recognition as sr
from Features import GoogleSearch
from win10toast import ToastNotifier
import webbrowser as web
import time
import os

engine = pyttsx3.init('sapi5')
voices = engine.getProperty('voices')
engine.setProperty('voices',voices[1].id)

def Speak(audio):
    print(" ")
    print(f"AI: {audio}")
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

os.startfile("E:\\jarvismain\\Body\\Listen.py")
os.startfile("E:\jarvismain\siri\piai3.py")

#def TakeCommand():

    #r = sr.Recognizer()

    #with sr.Microphone() as source:

        #print(": Listening....")

        #r.pause_threshold = 1

        #audio = r.listen(source)


    #try:

        #print(": Recognizing...")

        #query = r.recognize_google(audio,language='en-in')

        #print(f": Your Command : {query}\n")

    #except:
        #return ""

    #return query.lower()

def TaskExe():

    while True:

        query = TakeCommand()
        

        if 'google' in query:
            query=query.replace("jarvis","")
            if 'open' in query:
                web.open("https://www.google.com/")
                from Automations import ChromeAuto
                ChromeAuto()
            else:
                GoogleSearch(query)
        
        elif 'youtube' in query:
            Query = query.replace("jarvis","")
            query = Query.replace("youtube","")
            if 'open' in query:
                from Features import openyoutube
                openyoutube()
                from Automations import YouTubeAuto
                YouTubeAuto()
            
            else:
                from Features import YouTubeSearch
                YouTubeSearch(query)
                from Automations import YouTubeAuto
                YouTubeAuto()

        elif 'alarm' in query:
            from Features import Alarm
            Alarm(query)
        
        elif 'speed test' in query:
            from Features import SpeedTest
            SpeedTest()

        elif 'whatsapp message' in query:

            name = query.replace("whatsapp message","")
            name = name.replace("send ","")
            name = name.replace("to ","")
            Name = str(name)
            Speak(f"Whats The Message For {Name}")
            MSG = TakeCommand()
            from Automations import WhatsappMsg
            WhatsappMsg(Name,MSG)

        elif 'call' in query:
            from Automations import WhatsappCall
            name = query.replace("call ","")
            name = name.replace("jarvis ","")
            Name = str(name)
            WhatsappCall(Name)

        elif 'show chat' in query:
            Speak("With Whom ?")
            name = TakeCommand()
            from Automations import WhatsappChat
            WhatsappChat(name)

        elif 'siri' in query:
            print("siri opened now")
            while True:
                query=TakeCommand()    
                if 'siri close' in query:
                    break
                else:
                    file=open("E:\\jarvismain\\siri\\input.txt","w")
                    file.write(query)
                    file.close()

        elif 'write a note' in query:

            from Automations import Notepad

            Notepad()

        elif 'dismiss' in query:

            from Automations import CloseNotepad

            CloseNotepad()

        elif 'window' in query:
            from Automations import WindiowsAuto
            WindiowsAuto()

TaskExe()
