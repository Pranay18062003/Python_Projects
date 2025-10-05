from datetime import datetime
from os import startfile
import os
from pyautogui import click
from keyboard import press
from keyboard import press_and_release
from keyboard import write
from time import sleep
import pyttsx3
import speech_recognition as sr
from geopy.distance import great_circle
from geopy.geocoders import Nominatim
import geocoder
import webbrowser as web
import keyboard
from  time import sleep 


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
                sleep(0.5)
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

        #print(f": Your Command : {query}\n")

    #except:
        #return ""

    #return query.lower()

def WhatsappMsg(name,message):
     
    startfile("C:\\Users\\bemot\\AppData\\Local\\WhatsApp\\WhatsApp.exe")

    sleep(10)

    click(x=195, y=115)

    sleep(1)

    write(name)

    sleep(0.5)

    click(x=188, y=249)

    sleep(0.5)

    click(x=571, y=690)

    sleep(0.5)

    write(message)

    press('enter')

def WhatsappCall(name):

    startfile("C:\\Users\\bemot\\AppData\\Local\\WhatsApp\\WhatsApp.exe")

    sleep(10)

    click(x=195, y=115)

    sleep(1)

    write(name)

    sleep(1)

    click(x=188, y=249)

    sleep(1)

    click(x=571, y=690)

    sleep(1)

    click(x=1198, y=63)

def WhatsappChat(name):

    startfile("C:\\Users\\bemot\\AppData\\Local\\WhatsApp\\WhatsApp.exe")

    sleep(10)

    click(x=195, y=115)

    sleep(1)

    write(name)

    sleep(1)

    click(x=188, y=249)

    sleep(1)

    click(x=571, y=690)

    sleep(1)

def ChromeAuto():
    a=0
    while True:

        command=TakeCommand()
        query = str(command)
        command=command.replace("jarvis","")
        command=command.replace(" ","")

        

        if 'new tab' in query:

            press_and_release('ctrl + t')

        elif 'open' in query:

            name = query.replace("open ","")

            NameA = str(name)
            
            string = "https://www." + NameA + ".com"

            string_2 = string.replace(" ","")

            web.open(string_2)
        elif 'search' in query:
            query=query.replace("search","")
            if a==0:
                click(x=761, y=452)
                write(query)
                press("enter")
                a=a+1
            else:
                click(x=888, y=146)
                write(query)
                press("enter")
        
        elif'down' in query:
                click(x=1904, y=978)
            
        elif 'up'  in query:
                click(x=1904, y=140)
             
        elif 'close' in query:
            if 'window' in query:
                press_and_release('ctrl + w')
                break
            else:
                press_and_release('ctrl + w')

            
        
        elif 'switch tab' in query:

            tab = query.replace("switch tab ", "")
            Tab = tab.replace("to","")
            
            num = Tab

            bb = f'ctrl + {num}'

            press_and_release(bb)


        
        elif 'new window' in query:

            press_and_release('ctrl + n')
        elif 'first' in query:
            click(x=258, y=223)
        elif 'second' in query:
            click(x=327, y=227)
        
        elif 'third' in query:
            click(x=426, y=222)
        
        elif 'forth' in query:
            click(x=489, y=233)
        
        elif 'map' in query:
            click()

        elif 'history' in query:

            press_and_release('ctrl + h')

        elif 'download' in query:

            press_and_release('ctrl + j')

        elif 'bookmark' in query:

            press_and_release('ctrl + d')

            press('enter')

        elif 'incognito' in query:

            press_and_release('Ctrl + Shift + n')

def YouTubeAuto():
    while True:


        command=TakeCommand()
        query = str(command)
        try:

            if 'search' in query:
                query=query.replace("search","")
                query =query.replace("jarvis","")
                click(x=1202, y=119)

                if len(query)==0:
                    Speak("What To Search Sir ?")

                    search = TakeCommand()

                    write(search)

                    sleep(0.8)

                    press('enter')
                else:
                    write(query)

                    sleep(0.8)

                    press('enter')
                sleep(2)
            elif 'download' in query:
                from Features import DownloadYouTube
                DownloadYouTube()
                
                
            
            elif'down' in query:
                click(x=1904, y=978)
            
            elif 'up'  in query:
                click(x=1904, y=140)

            
            elif 'first' in query:
                click(x=631, y=300)
            
            elif 'second' in query:
                click(x=556, y=550)
            
            elif 'third' in query:
                click(x=610, y=826)
            elif 'close' in query:
              if 'window' in query:
                  keyboard.press_and_release('ctrl+w')
                  break
              else:
                  keyboard.press_and_release('ctrl+w')
                  
            elif 'add ' in query:
                click(x=1225, y=707)


            elif 'pause' in query:

                press('space bar')
            elif 'starting' in query:
                press("0")
            elif 'next' in query:

                press_and_release('SHIFT + n')
            

            elif 'play' in query:

                press('space bar')

            elif 'full screen' in query:

                press('f')
            elif 'small screen' in query:
                press('f')
            
            
            elif 'skip' in query:

                press('l')
            elif 'minimize window' in query:

                press_and_release('windows + m')

            elif 'back' in query:

                press('j')

            elif 'increase' in query:

                press_and_release('SHIFT + .')
            

            elif 'decrease' in query:

                press_and_release('SHIFT + ,')

            elif 'previous' in query:

                press_and_release('SHIFT + p')

            
            

            elif 'mute' in query:

                press('m')

            elif 'unmute' in query:

                press('m')

            
        except:
            pass

def WindiowsAuto():

    while True: 
        query=TakeCommand()


        if 'home screen' in query:

            press_and_release('windows + m')

        elif 'minimize' in query:

            press_and_release('windows + m')

        elif 'show start' in query:

            press('windows')

        elif 'open setting' in query:

            press_and_release('windows + i')

        elif 'open search' in query:

            press_and_release('windows + s')

        elif 'screen shot' in query:

            press_and_release('windows + SHIFT + s')

        elif 'restore windows' in  query:

            press_and_release('Windows + Shift + M')
        elif 'done' in query:
            break

        else:
            Speak("Sorry , No Command Found!")

def Notepad():

    Speak("Tell Me The Query .")
    Speak("I Am Ready To Write .")

    writes = TakeCommand()

    time = datetime.now().strftime("%H:%M")

    filename = str(time).replace(":","-") + "-note.txt"

    with open(filename,"w") as file:

        file.write(writes)

    path_1 = "E:\\jarvismain\\" + str(filename)

    path_2 = "E:\\jarvismain\\DataBase\\NotePad\\" + str(filename)

    os.rename(path_1,path_2)

    os.startfile(path_2)

def CloseNotepad():

    os.system("TASKKILL /F /im Notepad.exe")

