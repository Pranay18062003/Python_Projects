from time import sleep
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
import warnings
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.keys import Keys
import pathlib 
import speech_recognition as sr
import pyautogui


warnings.simplefilter("ignore")
url = "https://www.youtube.com/"
chrome_driver_path = 'Brain\\chromedriver.exe'
chrome_options = Options()
#chrome_options.add_argument("--headless=new")
chrome_options.add_experimental_option('excludeSwitches', ['enable-logging'])
chrome_options.add_argument('--log-level=3')
service = Service(chrome_driver_path)
user_agent = 'Mozilla/5.0 (Windows NT 6.1) AppleWebKit/537.2 (KHTML, like Gecko) Chrome/22.0.1216.0 Safari/537.2'
chrome_options.add_argument(f'user-agent={user_agent}')
driver = webdriver.Chrome(service=service, options=chrome_options)
driver.maximize_window()
driver.get(url)
sleep(5)

def takecommand():
    command = sr.Recognizer()
    with sr.Microphone() as source:
        print("listening...")
        command.pause_threshold =1
        command.energy_threshold=500
        command.dynamic_energy_threshold=500
        audio =command.listen(source)

        try:
            print("recog....")
            Query = command.recognize_google(audio,language='en-in')
            print(f"you said:{Query}")
        except Exception as Error:
             return "none"
    
        return Query         

driver.find_element(by=By.XPATH,value="/html/body/div[1]/div[2]/div/a").click()
driver.find_element(by=By.XPATH,value="/html/body/ytd-app/div[1]/div/ytd-masthead/div[4]/div[2]/ytd-searchbox/form/div[1]/div[1]/input").send_keys("messi")
sleep(1)
driver.find_element(by=By.XPATH,value="/html/body/ytd-app/div[1]/div/ytd-masthead/div[4]/div[2]/ytd-searchbox/button").click()


try:
    query=takecommand()

    if "second" or "two" in query:
        pyautogui.click(659,406,duration=2)
        sleep(5)
        
        #driver.find_element_by_xpath("/html/body/ytd-app/div[1]/ytd-page-manager/ytd-watch-flexy/div[5]/div[1]/div/div[1]/div[2]/div/div/ytd-").click()
        
        #driver.close()
    elif "first" in query:
        pyautogui.click(521,608,duration=2)
        

    print("hello")
except Exception as e:
    print(e)
print(pyautogui.position())
sleep(10)
input(" ")
