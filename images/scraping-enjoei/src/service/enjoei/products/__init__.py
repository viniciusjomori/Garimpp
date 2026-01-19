import re

from service.enjoei.products import clothes

category_filters = {
    "clothes": clothes.get_filters
}

def get_base_filters(query: dict) -> list[str]:
    filters = ["sr=same_country"]
    
    if q := query.get('query', None):
        filters.append(f'q={q}')

    for brand in query.get("brands", []):
        filters.append(f'b={brand}')
    
    if min_price := query.get('min_price', None):
        filters.append(f'pg={min_price}')

    if max_price := query.get('max_price', None):
        filters.append(f'pl={max_price}')
    
    return filters

def normalize_filters(filters):
    if not filters:
        return [[]]
    return [filters] if isinstance(filters[0], str) else filters

def get_search_url(filters: list) -> str:
    return f'https://www.enjoei.com.br/s?{"&".join(filters)}'

def get_search_urls(query: dict) -> list[str]:
    extra_filters = [[]]
    if category := query.get("category"):
        get_filters = category_filters[category['value']]
        filters = get_filters(category)
        extra_filters = normalize_filters(filters)
        
    base_filters = get_base_filters(query)

    return [
        get_search_url(base_filters + extra)
        for extra in extra_filters
    ]

def extract_id(url):
    match = re.search(r"-([0-9]+)\?", url)
    return match.group(1) if match else None