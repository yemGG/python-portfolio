import os
from selenium import webdriver
import time
import keyboard
from datetime import datetime
import math

sinavid = int(input("Sınav ID başlangıç: "))
stab = sinavid
sinavidbitis = int(input("Sınav ID bitiş: "))
testno = int(input("Test No başlangıç: "))

sinavidlist = set()
testnolist = set()

with open("dolulinkler1.txt", "r", encoding = "utf-8") as file:
    
    for i in file.readlines():
        sinavidlist.add(i.split("/")[5])
        testnolist.add(i.split("/")[6])

with open("dolulinkler2.txt", "r", encoding = "utf-8") as file:
    
    for i in file.readlines():
        sinavidlist.add(i.split("/")[5])
        testnolist.add(i.split("/")[6])

with open("dolulinkler3.txt", "r", encoding = "utf-8") as file:
    
    for i in file.readlines():
        sinavidlist.add(i.split("/")[5])
        testnolist.add(i.split("/")[6])

with open("dolulinkler4.txt", "r", encoding = "utf-8") as file:
    
    for i in file.readlines():
        sinavidlist.add(i.split("/")[5])
        testnolist.add(i.split("/")[6])


print(testnolist)
print(sinavidlist)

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

while keyboard.is_pressed("q") == False:
    
    if str(sinavid) in sinavidlist:
        sinavid += 1
        continue
    
    if str(testno) in testnolist:
        testno += 1
        continue
    
    url = "https://ais.osym.gov.tr/SoruResim/Soru/{}/{}/1".format(sinavid, testno)
    browser.get(url)
    
    try:
        browser.find_element_by_xpath("/html/body/img")
        print("Bulduk!")
        bulunan += 1
        
        with open("dolulinklerfree3.txt", "a", encoding = "utf-8") as file:
            file.write(url + "\n")
            
        break
    
            
    except:
        sinavid += 1
        testno += 1
    
    if testno > 500:
        
        testno = 100
        sinavid += 1
        
    if sinavidbitis < sinavid:
        sinavid = stab
        

bitis = datetime.timestamp(datetime.now())        

print("""
Kaldığım yer:
Sınav ID: {}
Test No: {}
""".format(sinavid, testno))

print("Bu turda {} tane link bulduk :)".format(bulunan))

sure = bitis - baslangic

print("Bu program:", math.floor(sure), "saniye sürdü")

print(datetime.now())