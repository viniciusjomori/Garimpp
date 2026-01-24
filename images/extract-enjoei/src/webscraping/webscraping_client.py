import time
import types

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.remote.webelement import WebElement

from webscraping.headless_options import options, service

class WebScrapingClient:
    def __init__(self, url, headless=True):
        
        self.driver = webdriver.Chrome(
            service=(service if headless == True else None),
            options=(options if headless == True else None)
        )
        self.driver.get(url)
    
    def get(self, url):
        self.driver.get(url)

    def find_element(
        self,
        by: By,
        value: str,
        element=None,
        min_wait=0,
        max_wait=0,
        until=EC.element_to_be_clickable
    ) -> WebElement:
        time.sleep(min_wait)

        if element == None:
            element = self.driver
        
        if max_wait <= 0:
            return element.find_element(by, value)

        if isinstance(until, types.FunctionType) and until.__module__ == EC.__name__:
            until = until((by, value))

        return WebDriverWait(element, (max_wait-min_wait)).until(until)

    def find_elements(
            self,
            by: By,
            value: str,
            element=None,
            min_wait=0,
            max_wait=0,
            until=EC.presence_of_all_elements_located
        ) -> list[WebElement]:

        if element == None:
            element = self.driver
        
        time.sleep(min_wait)

        if max_wait <= 0:
            return element.find_elements(by, value)
        
        if isinstance(until, types.FunctionType) and until.__module__ == EC.__name__:
            until = until((by, value))

        return WebDriverWait(element, (max_wait-min_wait)).until(until)

    def find_optional(self,
        by: By,
        value: str,
        element=None,
        min_wait=0,
        max_wait=0,
        until=EC.presence_of_all_elements_located
    ):
        elements = self.find_elements(by, value, element, min_wait, max_wait, until)

        return elements[0] if elements else None

    def wait_until(self, until, element=None, min_wait=0, max_wait=10):
        self.find_element(until=until, element=element, min_wait=min_wait, max_wait=max_wait)

    def quit(self):
        self.driver.quit()