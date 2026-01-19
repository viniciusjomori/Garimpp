from datetime import datetime, timedelta

def filter(product: dict, period: int) -> bool:
    now = datetime.now()
    ref_date = now - timedelta(days=period)

    create_date = datetime.strptime(product['create_date'],  "%Y-%m-%d %H:%M:%S.%f")

    status = product.get("status", None)
    if status == 'favorite':
        return True
    
    if status == 'blocked' or product['merge'] == "only_saved":
        return False

    return ref_date < create_date

def organize_report(queries: list[dict]):
    queries = sorted(
        queries,
        key=lambda q: q['report'].get("top", 0),
        reverse=True
    )

    for query in queries:
        period = int(query['report']['period'])
        products = [
            p for p in query['products']
            if filter(p, period)
        ]

        column = query['report']['column']
        ascending = query['report']['ascending']
        products = sorted(products, key=lambda p: p[column], reverse=ascending==False)

        query['products'] = products
    
    return queries