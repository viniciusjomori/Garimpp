from aws import ddb

def handler(event: dict, context: dict):
    users = ddb.get_items("USER")
    
    res = [{
        "user": user,
        "queries": ddb.get_items(user['sk'])
    } for user in users]
    
    return { "users": res }