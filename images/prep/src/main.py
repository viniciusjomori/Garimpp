from aws import ddb

def handler(event: dict, context: dict):
    users = ddb.get_items("USER")

    res = []

    for user in users:
        queries = ddb.get_items(user['sk'])
        queries = [q for q in queries if q.get("active", True)]
        item = {
            'user': user,
            'queries': queries
        }
        res.append(item)
    
    return { "users": res }