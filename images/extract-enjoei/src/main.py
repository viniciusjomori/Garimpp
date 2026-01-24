from pipelines import scrap_products

def handler(event: dict, context: dict):

    products = []

    for query in event.get("queries", []):

        products += scrap_products(query)
    
    return { "products": products }