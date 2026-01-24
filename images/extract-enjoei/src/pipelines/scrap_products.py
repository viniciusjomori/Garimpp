from service import enjoei

def scrap_products(query: dict):
    extracts = query.get("extracts", [])

    if extracts != [] and "ENJOEI" not in extracts:
        return []

    urls = enjoei.get_search_urls(query)

    products = []
    for url in urls:
        products += enjoei.scrap_products(url)

    for p in products:
        p['pk'] = query['sk']
        p['sk'] = f"PRODUCT#{p['id']}"
        p["origin"] = "ENJOEI"
        del p['id']

    return products