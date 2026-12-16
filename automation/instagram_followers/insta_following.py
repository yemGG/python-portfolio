import os
from selenium import webdriver
from datetime import datetime
import time

browser = webdriver.Chrome()
browser.get("https://instagram.com")

time.sleep(1)

browser.find_element_by_xpath("//*[@id='loginForm']/div/div[1]/div/label/input").send_keys(os.environ["IG_USERNAME"])
browser.find_element_by_xpath("//*[@id='loginForm']/div/div[2]/div/label/input").send_keys(os.environ["IG_PASSWORD"])
browser.find_element_by_xpath("//*[@id='loginForm']/div/div[3]/button/div").click()

time.sleep(3)

browser.find_element_by_xpath("//*[@id='react-root']/section/nav/div[2]/div/div/div[3]/div/div[5]/span").click()
time.sleep(1)
browser.find_elements_by_css_selector(".-qQT3")[0].click()
time.sleep(3)
browser.find_element_by_xpath("//*[@id='react-root']/section/main/div/header/section/ul/li[3]/a/span").click()
time.sleep(2)

jscommand = """
followers = document.querySelector(".isgrP");
followers.scrollTo(0,followers.scrollHeight);
var lenOfPage = followers.scrollHeight;
return lenOfPage
"""

lenOfPage = browser.execute_script(jscommand)

while True:
    
    fark = 0
    bas = datetime.timestamp(datetime.now())
    
    while fark < 10:
        lenOfPage = browser.execute_script(jscommand)
        son = datetime.timestamp(datetime.now())
        fark = son - bas
        
    templen = lenOfPage
    time.sleep(3)
    lenOfPage = browser.execute_script(jscommand)
    
    if lenOfPage == templen:
        break

allfoll = browser.find_elements_by_css_selector("._0imsa ")

with open("following.txt", "w", encoding = "utf-8") as file:
    for i in allfoll:
        file.write(i.text + "\n")











