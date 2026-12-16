import os
from selenium import webdriver
import time
import keyboard

sinavid = int(input("Sınav ID başlangıç: "))
testno = int(input("Test No başlangıç: "))

browser = webdriver.Chrome()
time.sleep(2)
bulunan = 0

while keyboard.is_pressed("q") == False and sinavid < 10000:
    
    url = "https://ais.osym.gov.tr/SoruResim/Soru/{}/{}/1".format(sinavid, testno)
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
    
    try:
        browser.find_element_by_xpath("/html/body/img")
        print("Bulduk!")
        bulunan += 1
        testno += 1
        with open("dolulinkler.txt", "a", encoding = "utf-8") as file:
            file.write(url + "\n")
            
    except:
        testno += 4
    
    if testno > 1000:
        
        testno = 0
        sinavid += 1
        
print("""Kaldığım yer:
Sınav ID: {}
Test No: {}""".format(sinavid, testno))
print("Bu turda {} tane link bulduk :)".format(bulunan))