# Import necessary packages
from time import sleep
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
import warnings
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.keys import Keys
import pathlib 
import speech_recognition as sr

warnings.simplefilter("ignore")
url = "https://pi.ai/talk"
scriptDirectory = pathlib.Path().absolute()
chrome_driver_path = 'E:\jarvismain\siri\chromedriver.exe'
chrome_options = Options()
chrome_options.add_argument("--headless=new")
chrome_options.add_experimental_option('excludeSwitches', ['enable-logging'])
chrome_options.add_argument('--log-level=3')
service = Service(chrome_driver_path)
user_agent = 'Mozilla/5.0 (Windows NT 6.1) AppleWebKit/537.2 (KHTML, like Gecko) Chrome/22.0.1216.0 Safari/537.2'
chrome_options.add_argument(f'user-agent={user_agent}')
driver = webdriver.Chrome(service=service, options=chrome_options)
driver.maximize_window()
driver.get(url)
sleep(10)

def Introduction():

    try:
        
        driver.find_element(by=By.XPATH,value="/html/body/div/main/div/div/div[3]/div[1]/div[4]/div/div/textarea").send_keys("Hello")
    
    except:
        driver.find_element(by=By.XPATH,value="/html/body/div/main/div/div/div[3]/div[1]/div[4]/div/div/textarea").send_keys("Hello")

    sleep(1)
    driver.find_element(by=By.XPATH,value="/html/body/div/main/div/div/div[3]/div[1]/div[4]/div/button").click()
    sleep(1)
    driver.find_element(by=By.XPATH,value="/html/body/div/main/div/div/div[3]/div[3]/div/div[2]/button").click()
    sleep(1)
    try:
        VoicesToBeChoosen = "5"
        XPathVoice = f"/html/body/div/main/div/div/div[3]/div[3]/div/div[1]/button[{VoicesToBeChoosen}]"
        driver.find_element(by=By.XPATH,value=XPathVoice).click()
        sleep(1)

        try:
            driver.find_element(by=By.XPATH,value="/html/body/div/main/div/div/div[3]/div[3]/div/div[2]/button[2]").click()
        except:
            pass
            
    except:
        pass

    FileHistory = open("E:\\jarvismain\siri\\Chatnumberpi.txt","w")
    FileHistory.write('1')
    FileHistory.close()
    FileReadNow = open("E:\\jarvismain\\siri\\piHistory.txt","w")
    FileReadNow.write('1')
    FileReadNow.close()

def PopUpRemover():

    try:
        popup = driver.find_element(by=By.XPATH,value="/html/body/div/main/div/div/button").is_enabled()
        if str(popup)=="True":
            driver.find_element(by=By.XPATH,value="/html/body/div/main/div/div/button").click()
            driver.find_element(by=By.XPATH,value="/html/body/div/main/div/div/button").click()
            driver.find_element(by=By.XPATH,value="/html/body/div/main/div/div/div[1]/div[2]/div[2]/button[2]").click()
            sleep(2)

        else:
            pass

    except:
        pass

def QuerySender(Query):

    Query = str(Query)

    try:
        driver.find_element(by=By.XPATH,value="/html/body/div/main/div/div/div[3]/div[1]/div[4]/div/div/textarea").send_keys(Query)

    except:
        driver.find_element(by=By.XPATH,value="/html/body/div/main/div/div/div[3]/div[1]/div[4]/div/div/textarea").send_keys(Query)
    

    sleep(0.5)

def ButtonClicker():

    while True:

        SendButton = driver.find_element(by=By.XPATH,value="/html/body/div/main/div/div/div[3]/div[1]/div[4]/div/button").is_enabled()

        if SendButton==True:
            sleep(2)
            driver.find_element(by=By.XPATH,value="/html/body/div/main/div/div/div[3]/div[1]/div[4]/div/button").click()
            sleep(1)
            break

def AnswerReturn(Query):

    Query = str(Query)

    try:
        driver.find_element(by=By.XPATH,value="/html/body/div/main/div/div/div[3]/div[1]/div[4]/div/div/textarea").send_keys(Query)

    except:
        driver.find_element(by=By.XPATH,value="/html/body/div/main/div/div/div[3]/div[1]/div[4]/div/div/textarea").send_keys(Query)

    sleep(0.5)

    while True:

        SendButton = driver.find_element(by=By.XPATH,value="/html/body/div/main/div/div/div[3]/div[1]/div[4]/div/button").is_enabled()

        if True==SendButton:

            try:
                Text = driver.find_element(by=By.XPATH,value="/html/body/div/main/div/div/div[3]/div[1]/div[2]/div/div/div/div[3]/div/div/div[2]/div[2]/span").text
                print(f"Ai:",Text)
                sleep(0.5)
                try:
                    driver.find_element(by=By.XPATH,value="/html/body/div/main/div/div/div[3]/div[1]/div[4]/div/div/textarea").clear()

                except:
                    driver.find_element(by=By.XPATH,value="/html/body/div/main/div/div/div[3]/div[1]/div[4]/div/div/textarea").clear()

                sleep(0.5)

            
            except:
                Text = driver.find_element(by=By.XPATH,value='/html/body/div/main/div/div/div[3]/div[1]/div[2]/div/div/div/div[3]/div/div/div[2]/div[2]/span').text
                print(f"Ai:",Text)
                sleep(0.5)
                try:
                    driver.find_element(by=By.XPATH,value="/html/body/div/main/div/div/div[3]/div[1]/div[4]/div/div/textarea").clear()

                except:
                    driver.find_element(by=By.XPATH,value="/html/body/div/main/div/div/div[3]/div[1]/div[4]/div/div/textarea").clear()

                sleep(0.5)
            
            FileHistory = open("E:\jarvismain\siri\Chatnumberpi.txt","w")
            FileHistory.write('1')
            FileHistory.close()

            break
        
        else:
            FileRead = open("E:\\jarvismain\\siri\\Chatnumberpi.txt","r")
            Data = FileRead.read()
            FileRead.close()

            if str(Data)=='80':
                driver.refresh()
                sleep(2)

                try:
                    Text = driver.find_element(by=By.XPATH,value="/html/body/div/main/div/div/div[1]/div[2]/div/div/div[3]/div/div/div[2]/div").text
                    print(Text)
                    sleep(0.5)

                    try:
                        driver.find_element(by=By.XPATH,value="/html/body/div/main/div/div/div[1]/div[4]/div/div/div/div/textarea").clear()

                    except:
                        driver.find_element(by=By.XPATH,value="/html/body/div/main/div/div/div[1]/div[4]/div/div[2]/div/div/textarea").clear()

                    sleep(0.5)

                except:
                    Text = driver.find_element(by=By.XPATH,value='//*[@id="__next"]/main/div/div/div[1]/div[2]/div/div/div[3]/div/div/div[2]/div').text
                    print(Text)
                    sleep(0.5)
                    try:
                        driver.find_element(by=By.XPATH,value="/html/body/div/main/div/div/div[1]/div[4]/div/div[2]/div/div/textarea").clear()

                    except:
                        driver.find_element(by=By.XPATH,value="/html/body/div/main/div/div/div[1]/div[4]/div/div[2]/div/div/textarea").clear()

                    sleep(0.5)
                    
                break

            else:
                FileRead = open("E:\\jarvismain\\siri\\Chatnumberpi.txt","r")
                Data = FileRead.read()
                FileRead.close()
                FileHistory = open("E:\\jarvismain\\siri\\Chatnumberpi.txt","w")
                NewData = int(Data) + 1
                NewData = str(NewData)
                FileHistory.write(NewData)
                FileHistory.close()
                sleep(0.5)

def NotNowChecker():

    try:
        driver.find_element(by=By.XPATH,value="/html/body/div/main/div/div/div[1]/div/div/div[2]/button").click()
        sleep(1)

    except:
        pass
    
    try:
        driver.find_element(by=By.XPATH,value="/html/body/div/main/div/div/div[1]/div/div/div/div[2]/button").click()
        sleep(1)

    except:
        pass
    
PopUpRemover()
Introduction()

while True:

    
    try:
           
        File = open("E:\\jarvismain\\siri\\input.txt","r")
        Data = File.read()
        File.close()
        FileHistory = open("E:\\jarvismain\\siri\\HistoryChat.txt","r")
        DataHistory = FileHistory.read()
        FileHistory.close()
        if str(Data)==str(DataHistory):
                sleep(0.5)
                pass

        else:
            Query = Data
            print(" ")
            print(f"user said:{Query}")
            print(" ")
            File = open("E:\\jarvismain\\siri\\piHistory.txt","r")
            DataRead = File.read()
            File.close()

            if str(DataRead)=="49":
                driver.delete_all_cookies()
                sleep(2)
                driver.refresh()
                driver.refresh()
                driver.refresh()
                sleep(2)
                QuerySender(Query=Query)
                ButtonClicker()
                NotNowChecker()
                AnswerReturn(Query=Query)
                FileReadNow = open("E:\\jarvismain\\siri\\piHistory.txt","w")
                FileReadNow.write('1')
                FileReadNow.close()
                
            else:
                try:
                    QuerySender(Query=Query)
                    ButtonClicker()
                    NotNowChecker()
                    AnswerReturn(Query=Query)
                    FileReadNow = open("E:\\jarvismain\\siri\\piHistory.txt","w")
                    NewDataRead = int(DataRead) + 1
                    FileReadNow.write(str(NewDataRead))
                    FileReadNow.close()

                except Exception as e:
                    print(e)
                FileHistory = open("E:\\jarvismain\\siri\\HistoryChat.txt","w")
                FileHistory.write(Data)
                FileHistory.close()
    except Exception as e:
         print(e)