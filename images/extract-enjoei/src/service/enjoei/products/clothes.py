subcategories = {
    "pants": "calcas",
    "shirts": "camisas",
    "tshirts": "blusas",
    "shorts": "shorts-e-bermudas",
    "jackets": "casacos-e-jaquetas",
    "socks": "meias",
    "vests": "coletes",
    "jumpsuits": "macacoes",
    "skirts": "saias",
    "dresses": "vestidos",
    "suits": {
        "m": "blazers-e-ternos",
        "f": "terninhos"
    }
}

genders = {
    'm': 'masculino',
    'f': 'feminino'
}

def map_subcategory(subcategory, gender: str):
    e_sub = subcategories[subcategory]

    if isinstance(e_sub, dict):
        e_sub = e_sub[gender]

    g = genders[gender]
    return f's={g}-roupas-{e_sub}'

def get_gender_filters(query: dict, gender: str):
    search_gender = genders[gender]
    
    filters = [
        f"cat={search_gender}-roupas",
        f'd={search_gender}'
    ]
    
    for size in query.get("shirt_sizes", []):
        filters.append(f'st[sc]={size}')
    
    for size in query.get("pants_sizes", []):
        filters.append(f'st[sw]={size}')

    for s in query.get("subcategories", []):
        sub = map_subcategory(s, gender)
        filters.append(f'{sub}')
    
    return filters

def get_filters(query: dict) -> list[str] | list[list[str]]:
    gender = query.get('gender', None)

    if gender:
        return get_gender_filters(query, gender)

    return [
        get_gender_filters(query, 'm'),
        get_gender_filters(query, 'f'),
    ]