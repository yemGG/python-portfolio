import os
from selenium import webdriver
import time
import keyboard
from datetime import datetime

sinavid = int(input("Sınav ID başlangıç: "))
sinavidbitis = int(input("Sınav ID bitiş: "))
testno = int(input("Test No başlangıç: "))

browser = webdriver.Chrome()
url = "https://ais.osym.gov.tr/SoruResim/Soru/{}/{}/1".format(sinavid, testno)
browser.get(url)

time.sleep(2)
bulunan = 0

try:
    giris = browser.find_element_by_xpath("//*[@id='btnSubmitLogin']")
    tc = browser.find_element_by_xpath("//*[@id='TcKimlikNo']")
    sifre = browser.find_element_by_xpath("//*[@id='Sifre']")
    tc.send_keys(os.environ["OSYM_TC"])
    sifre.send_keys(os.environ["OSYM_PASSWORD"])
    giris.click()
    time.sleep(1)
        
except:
    pass

url = "https://ais.osym.gov.tr/SoruResim/Soru/8404/261/1"
browser.get(url)

try:
    giris = browser.find_element_by_xpath("//*[@id='btnSubmitLogin']")
    tc = browser.find_element_by_xpath("//*[@id='TcKimlikNo']")
    sifre = browser.find_element_by_xpath("//*[@id='Sifre']")
    tc.send_keys(os.environ["OSYM_TC"])
    sifre.send_keys(os.environ["OSYM_PASSWORD"])
    giris.click()
    time.sleep(1)
        
except:
    pass

baslangic = datetime.timestamp(datetime.now())

while keyboard.is_pressed("q") == False and sinavid <= sinavidbitis:
    
    url = "https://ais.osym.gov.tr/SoruResim/Soru/{}/{}/1".format(sinavid, testno)
    browser.get(url)
    
    try:
        browser.find_element_by_xpath("/html/body/img")
        print("Bulduk!")
        bulunan += 1
        testno += 1
        
        with open("dolulinkler1.txt", "a", encoding = "utf-8") as file:
            file.write(url + "\n")
            
    except:
        testno += 1
    
    if testno > 1000:
        
        testno = 100
        sinavid += 4
        with open("kaldigiyer1.txt", "r+", encoding = "utf-8") as file:
            file.write(str(sinavid))
        
bitis = datetime.timestamp(datetime.now())        

print("""
Kaldığım yer:
Sınav ID: {}
Test No: {}
""".format(sinavid, testno))

print("Bu turda {} tane link bulduk :)".format(bulunan))

sure = bitis - baslangic

print("Bu program:", sure, "saniye sürdü")