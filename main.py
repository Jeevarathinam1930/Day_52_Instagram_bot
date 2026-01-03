from selenium import webdriver
import os
from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as ec
from selenium.webdriver.common.keys import Keys
from selenium.common.exceptions import ElementClickInterceptedException
from time import sleep
url="https://www.instagram.com/"
email_id=os.environ.get('email_id')
password=os.environ.get('password')
search_account="actorvijay"
class instagram:
    def __init__(self):
        driver_options=webdriver.ChromeOptions()
        driver_options.add_experimental_option("detach",True)
        self.driver=webdriver.Chrome(options=driver_options)
        self.wait=WebDriverWait(self.driver,5)
    def login(self):
        try:
            self.driver.get(url=url)
            email=self.wait.until(ec.presence_of_element_located((By.XPATH,'//*[@id="loginForm"]/div[1]/div[1]/div/label/input')))
            email.send_keys(email_id,Keys.ENTER)
            id_password=self.wait.until(ec.presence_of_element_located((By.XPATH,'//*[@id="loginForm"]/div[1]/div[2]/div/label/input')))
            id_password.send_keys(password,Keys.ENTER)
            sleep(7)
            save=self.driver.find_element(By.CLASS_NAME,"x1n5bzlp")
            save.click()
        except Exception as e:
            print(e)
    def find_account(self):
        try:
            sleep(5)
            self.driver.get(f"https://www.instagram.com/{search_account}/followers/")
            sleep(2)
            self.follow=self.wait.until(ec.presence_of_element_located((By.XPATH,'/html/body/div[1]/div/div/div[2]/div/div/div[1]/div[2]/div[1]/section/main/div/div/header/div/section[2]/div/div[3]/div[2]/a')))
            self.follow.click()
        except Exception as e:
            print(e)
    def Follow(self):
        try:
            sleep(5)
            followers=self.driver.find_elements(by=By.CSS_SELECTOR,value="button")
            j=1
            for i in followers:
                if j<3: #to skip the first two button which is not inside the followers page
                    pass
                elif j>12:
                    print("10 follow requests are given successfully!")
                    break
                else:
                    i.click()
                    sleep(2.5)
                j=j+1
        except ElementClickInterceptedException:
            cancel_button = self.driver.find_element(by=By.XPATH, value="//button[contains(text(), 'Cancel')]")
            cancel_button.click()
        except Exception as e:
            print(e)
bot=instagram()
bot.login()
bot.find_account()
bot.Follow()
bot.driver.close()
