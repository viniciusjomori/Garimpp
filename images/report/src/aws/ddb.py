import os
import boto3
from boto3.dynamodb.conditions import Key

ddb_client = boto3.resource("dynamodb")
table = ddb_client.Table(os.getenv("AWS_DDB_TABLE"))

def get_item(pk: str, sk: str) -> dict | None:
    res = table.get_item(Key={'pk': pk, 'sk': sk})
    return res.get("Item", None)

def get_items(pk: str) -> list[dict]:
    resp = table.query(
        KeyConditionExpression=Key("pk").eq(pk)
    )

    return resp["Items"]

def put_item(item: dict):
    table.put_item(Item=item)

def delete_item(pk: str, sk: str):
    table.delete_item(Key={"pk": pk, "sk": sk})
