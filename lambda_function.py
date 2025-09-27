import json
import boto3
import os

# Read environment variables
DYNAMODB_TABLE = os.environ["DYNAMODB_TABLE"]
REGION = os.environ["REGION"]

# Initialize DynamoDB resource
dynamodb = boto3.resource("dynamodb", region_name=REGION)
table = dynamodb.Table(DYNAMODB_TABLE)

def lambda_handler(event, context):
    """
    Triggered by SQS
    Processes incoming stock messages and inserts into DynamoDB
    """
    for record in event.get("Records", []):
        message = json.loads(record["body"])
        item = {
            "StockSymbol": message["symbol"],
            "Timestamp": message["time"],
            "StockName": message["name"],
            "Price": str(message["price"]),
            "High": str(message["high"]),
            "Low": str(message["low"])
        }
        table.put_item(Item=item)
        print(f"Inserted: {item}")

    return {
        "statusCode": 200,
        "body": json.dumps({"message": "Processed successfully"})
    }
