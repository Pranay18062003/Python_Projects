import os
from playsound import playsound
import datetime


extracted_time = open('E:\\jarvismain\\Data.txt','rt')
time = extracted_time.read()
Time = str(time)

delete_time = open("E:\\jarvismain\\Data.txt",'r+')
delete_time.truncate(0)
delete_time.close()

def RingerNow(time):

    time_to_set = str(time)
    time_now = time_to_set.replace("jarvis","")
    time_now = time_now.replace(" ","")
    time_now = time_now.replace("set alarm for ","")
    time_now = time_now.replace("set","")
    time_now = time_now.replace(" ","")

    time_now = time_now.replace("alarm","")
    time_now = time_now.replace(" ","")
    time_now = time_now.replace("for","")
    time_now = time_now.replace("and",":")
    time_now = time_now.replace("kar","")
    time_now = time_now.replace("do","")
    time_now = time_now.replace("per","")



    Alarm_Time = str(time_now)
    print(f"Alarm is set-->{Alarm_Time}")

    while True:

        current_time = datetime.datetime.now().strftime("%H:%M")

        if current_time == Alarm_Time:
            print("Wake Up Sir , It's Time To Work .")
            playsound("E:\\jarvismain\\DataBase\\Sounds\\1.mp3")

        elif current_time>Alarm_Time:
            break

RingerNow(Time)

