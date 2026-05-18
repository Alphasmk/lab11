import os
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options

def get_driver():
    options = Options()
    options.add_argument('--headless')
    options.add_argument('--no-sandbox')
    options.add_argument('--disable-dev-shm-usage')
    driver = webdriver.Chrome(options=options)
    return driver

FILE_PATH = f"file://{os.path.abspath('index.html')}"

def test_header_text():
    driver = get_driver()
    driver.get(FILE_PATH)
    header = driver.find_element(By.ID, 'header')
    assert header.text == "Регистрация"
    driver.quit()

def test_button_text():
    driver = get_driver()
    driver.get(FILE_PATH)
    btn = driver.find_element(By.ID, 'submitBtn')
    assert btn.text == "Отправить"
    driver.quit()

def test_form_exists():
    driver = get_driver()
    driver.get(FILE_PATH)
    form = driver.find_element(By.ID, 'myForm')
    assert form is not None
    driver.quit()