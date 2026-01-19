def flat_data(queries: list[dict], scrapped_products: list[dict]) -> list[dict]:
    query_index = {
        query["sk"]: {**query, "products": []}
        for query in queries
    }

    for scraper in scrapped_products:
        for product in scraper.get("products", []):
            query_sk = product.get("pk")
            if query_sk in query_index:
                query_index[query_sk]["products"].append(product)

    return list(query_index.values())
