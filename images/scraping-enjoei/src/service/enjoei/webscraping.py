import os

from selenium.webdriver.common.by import By
from selenium.webdriver.remote.webelement import WebElement

from webscraping import WebScrapingClient
from .products import extract_id

headless = os.getenv("WEBDRIVER_HEADLESS", True)
webscrap = WebScrapingClient('https://enjoei.com.br', headless)

def scrap_product(card: WebElement):
    name_element = card.find_element(By.CLASS_NAME, 'c-product-card__title')
    name = name_element.text
    
    price_element = card.find_element(By.CSS_SELECTOR, '.c-product-card__price span')
    price_text = price_element.text[3:]
    price = price_text.replace('.', '').replace(',', '.')
    
    brand_element = card.find_element(By.CLASS_NAME, 'c-product-card__brand')
    brand = brand_element.text
    
    size_element = card.find_element(By.CLASS_NAME, 'c-product-card__size')
    size = size_element.text
    
    url_element = card.find_element(By.TAG_NAME, "a")
    url = url_element.get_attribute("href")

    img_element = card.find_element(By.TAG_NAME, 'img')
    img = img_element.get_attribute("src")

    product_id = extract_id(url)

    yy_btn = webscrap.find_optional(
        By.CLASS_NAME,
        "yeah-yeah-button__counter",
        element=card
    )

    if yy_btn:
        yy_nums = yy_btn.find_elements(By.TAG_NAME, 'span')
        yy_count = ''.join([n.text for n in yy_nums])
        yy_count = int(yy_count)
    else:
        yy_count = 0

    return {
        'id': product_id,
        "name": name,
        "price": price,
        "brand": brand,
        "size": size,
        "url": url,
        "image_url": img,
        'favorites_count': yy_count
    }

def scrap_products(url):
    webscrap.get(url)

    products = []
    while True:
        blank = webscrap.find_optional(
            By.CSS_SELECTOR,
            '.c-blank-slate .c-blank-slate__button',
            min_wait=1
        )
        if blank.text == 'navegar no enjoei':
            break
        
        product_cards = webscrap.find_elements(
            By.CSS_SELECTOR,
            '.c-product-feed__list__wrapper > .c-product-card',
            max_wait=10
        )
        
        for card in product_cards:
            product = scrap_product(card)
            products.append(product)

        next_btn = webscrap.find_optional(By.CSS_SELECTOR, 'a[rel="next"]')

        if not next_btn:
            break

        next_page = next_btn.get_dom_attribute("href")
        if next_page == "#":
            break
        
        webscrap.get(next_btn.get_attribute('href'))
    
    return products