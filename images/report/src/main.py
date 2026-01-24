from aws import ses
from pipelines import (
    flat_data,
    persist_products,
    merge_products,
    organize_report,
    get_html_content
)

def handler(event: dict, context: dict):
    user = event['user']
    queries = flat_data(event["queries"], event['products'])

    for query in queries:
        query["products"] = merge_products(
            query['sk'],
            query["products"]
        )

        persist_products(query['products'])

    queries = organize_report(queries)

    html_content = get_html_content(
        [(q['name'], q['products']) for q in queries]
    )

    ses.send(
        content=html_content,
        subject="Garimpp Alert",
        to=[user['email']],
        cc=[user['cc']] if user.get("cc", None) else None,
    )

    return {
        "status": 200,
        "data": {
            'user': user,
            'queries': queries
        }
    }