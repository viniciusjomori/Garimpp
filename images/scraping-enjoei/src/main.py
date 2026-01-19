from datetime import datetime

from pipelines import scrap_products

now = datetime.now().strftime('%Y-%m-%d %Hh%M')

def handler(event: dict, context: dict):

    products = []

    for query in event.get("queries", []):

        products += scrap_products(query)
    
    return { "products": products }