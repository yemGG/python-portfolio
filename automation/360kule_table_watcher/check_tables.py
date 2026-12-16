import os
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.common.action_chains import ActionChains
import time
import requests
from datetime import datetime
from selenium.webdriver.chrome.options import Options

def send_pushbullet_notification(title, body):
    API_KEY = os.environ['PUSHBULLET_API_KEY']
    url = 'https://api.pushbullet.com/v2/pushes'
    headers = {'Access-Token': API_KEY, 'Content-Type': 'application/json'}
    data = {
        "type": "note",
        "title": title,
        "body": body
    }
    
    response = requests.post(url, json=data, headers=headers)
    if response.status_code == 200:
        print("Bildirim başarıyla gönderildi!")
    else:
        print(f"Bildirim gönderilemedi: {response.status_code} - {response.text}")

def find_dolu_circles(driver, target_ids):
    circles = driver.find_elements(By.TAG_NAME, 'circle')
    dolu_circles = []
    
    for circle in circles:
        element_id = circle.get_attribute('id')  # ID değerini al
        element_class = circle.get_attribute('class')  # Class değerini al
        
        if element_id in target_ids and element_class != 'dolu':
            dolu_circles.append(element_id)  # Dolu olan masayı listeye ekle
    
    return dolu_circles

def check_tables(hatasay):
    try:

        # ChromeDriver'ın yolunu belirtin
        chromedriver_path = os.environ.get("CHROMEDRIVER_PATH", "chromedriver")

        # Tarayıcı servisini başlat
        chrome_options = Options()
        chrome_options.add_argument("--headless")  # Headless mode
        chrome_options.add_argument("--disable-gpu")  # GPU devre dışı
        chrome_options.add_argument("--window-size=1920,1080")  # Tarayıcı boyutunu ayarla
        chrome_options.add_argument("--disable-dev-shm-usage")  # Bellek sınırlamalarını azalt
        chrome_options.add_argument("--no-sandbox")  # Linux'ta güvenli ortamı devre dışı bırak
        service = Service(chromedriver_path)
        driver = webdriver.Chrome(service=service, options=chrome_options)
        # Gitmek istediğiniz URL
        url = "https://rezervasyon.360kule.com/"
        driver.get(url)

        button = WebDriverWait(driver, 10).until(
        EC.element_to_be_clickable((By.XPATH, '//*[@id="importantMessagesModal"]/div/div/div[3]/button')))
        button.click()
        time.sleep(2)
        button2 = WebDriverWait(driver, 10).until(
        EC.element_to_be_clickable((By.XPATH, '//*[@id="calendar-icon"]')))
        button2.click()
        time.sleep(2)
        button3 = WebDriverWait(driver, 10).until(
        EC.element_to_be_clickable((By.XPATH, '//*[@id="mc-picker__month--next"]')))
        button3.click()
        time.sleep(2)
        button4 = WebDriverWait(driver, 10).until(
        EC.element_to_be_clickable((By.XPATH, '/html/body/div[3]/div[2]/div[2]/table/tbody/tr[3]/td[5]')))
        button4.click()
        time.sleep(2)
        button5 = WebDriverWait(driver, 10).until(
        EC.element_to_be_clickable((By.XPATH, '//*[@id="lbltimeslot-11"]')))
        button5.click()
        time.sleep(2)

        # Kontrol edilecek ID'ler
        target_ids = ['23', '24', '25', '1', '2', '3', '4']

        # Tüm <circle> elementlerini bul
        dolu_circles = find_dolu_circles(driver, target_ids)

        if dolu_circles:
            message = f"Boş olan masalar: {', '.join(dolu_circles)}"
            send_pushbullet_notification("Masa Durumu", message)
        else:
            print("Boş masa yok.")


    except:
        hatasay += 1

        current_time = datetime.now()
        formatted_time = current_time.strftime("%H:%M:%S")

        print("hata alındı", formatted_time)
        message = "hata alındı."
        send_pushbullet_notification(f"Son Masa Durumu:{dolu_circles}", message)

    finally:
        # Tarayıcıyı kapat
        driver.quit()

hatasay = 0

while True:
    if hatasay >= 3:
        message = "3 defa hata alındı"
        send_pushbullet_notification("Break", message)
        break
    check_tables(hatasay)
    time.sleep(180)