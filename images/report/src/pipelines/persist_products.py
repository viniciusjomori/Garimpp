from datetime import datetime
from decimal import Decimal

from aws import ddb

def persist_products(products: list[dict]) -> list[dict]:

    for product in products:
        now = datetime.now()

        if product['merge'] == 'only_saved':
            continue
        
        elif product['merge'] == 'only_scrapped':
            product['create_date'] = str(now)
        
        product['update_date'] = str(now)
        product['price'] = Decimal(product['price'])
        
        ddb.put_item(product)

    return products