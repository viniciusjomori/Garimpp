from datetime import datetime
from decimal import Decimal

from aws import ddb

def merge(scrapped, saved):
    scrap_map = {(i["pk"], i["sk"]): i for i in scrapped}
    saved_map = {(i["pk"], i["sk"]): i for i in saved}

    all_keys = set(scrap_map.keys()) | set(saved_map.keys())

    result = []

    for key in all_keys:
        s = scrap_map.get(key)
        d = saved_map.get(key)

        if s and d:
            merge_result = "both"
        elif s:
            merge_result = "only_scrapped"
        else:
            merge_result = "only_saved"

        merged_obj = {}

        if d: merged_obj.update(d)
        if s: merged_obj.update(s)

        merged_obj["merge"] = merge_result

        result.append(merged_obj)

    return result

def merge_products(query_id, scrapped_products, query_period=2) -> list[dict]:
    saved_products = ddb.get_items(query_id)

    all_products = merge(scrapped_products, saved_products)

    for product in all_products:
        now = datetime.now()

        if product['merge'] == 'only_saved':
            continue
        
        elif product['merge'] == 'only_scrapped':
            product['create_date'] = str(now)
        
        product['update_date'] = str(now)
        product['price'] = Decimal(product['price'])
        ddb.put_item(product)
    
    return all_products
