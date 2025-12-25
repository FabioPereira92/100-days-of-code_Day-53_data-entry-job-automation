import requests
from bs4 import BeautifulSoup
from selenium import webdriver
from selenium.webdriver.common.by import By
import time

FORM_URL = "https://docs.google.com/forms/d/e/1FAIpQLSfrc8ZfiiWfzETWc8XjYca38sEywuay7axkmFEQsz9w99DxVg/viewform?usp=publish-editor"
ZILLOW_URL = "https://appbrewery.github.io/Zillow-Clone/"
SHEETS_URL = "https://docs.google.com/forms/d/1wZaxjBDT3TGkVUdYUUu-y43T1DYYkTEtS_zwcIVsBEQ/edit#responses"

response = requests.get(ZILLOW_URL)
soup = BeautifulSoup(response.text, "html.parser")
all_links = [link.get("href") for link in soup.select("article div div a")]
new_all_links = []
for i in range(0, len(all_links), 2):
    new_all_links += [all_links[i]]
prices = [price.get_text().split("+")[0].split("/")[0].strip() for price in soup.select("article div div span")]
addresses = [address.get_text().strip() for address in soup.select("article div address")]

chrome_options = webdriver.ChromeOptions()
chrome_options.add_experimental_option("detach", True)
driver = webdriver.Chrome()
for i in range(len(new_all_links)):
    driver.get(FORM_URL)
    time.sleep(2)
    address_input = driver.find_element(By.XPATH, '//*[@id="mG61Hd"]/div[2]/div/div[2]/div[1]/div/div/div[2]/div/div[1]/div/div[1]/input')
    address_input.send_keys(addresses[i])
    price_input = driver.find_element(By.XPATH, '//*[@id="mG61Hd"]/div[2]/div/div[2]/div[2]/div/div/div[2]/div/div[1]/div/div[1]/input')
    price_input.send_keys(prices[i])
    link_input = driver.find_element(By.XPATH, '//*[@id="mG61Hd"]/div[2]/div/div[2]/div[3]/div/div/div[2]/div/div[1]/div/div[1]/input')
    link_input.send_keys(new_all_links[i])
    submit_button = driver.find_element(By.XPATH, '//*[@id="mG61Hd"]/div[2]/div/div[3]/div[1]/div[1]/div')
    submit_button.click()
    time.sleep(2)


