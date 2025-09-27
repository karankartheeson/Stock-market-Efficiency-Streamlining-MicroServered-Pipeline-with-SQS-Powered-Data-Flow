# send_to_sqs.py
import json
import boto3
from api_fetcher import fetch_stock_data
from config import SQS_QUEUE_URL, AWS_REGION

# Initialize SQS client
sqs_client = boto3.client("sqs", region_name=AWS_REGION)

def send_to_sqs():
    """
    Fetch stock data from API and send it as a message to SQS
    """
    stock_data = fetch_stock_data()
    if stock_data:
        response = sqs_client.send_message(
            QueueUrl=SQS_QUEUE_URL,
            MessageBody=json.dumps(stock_data)
        )
        print(f"Sent to SQS. MessageId: {response.get('MessageId')}")
    else:
        print("No data fetched from API.")

if __name__ == "__main__":
    # You can run it repeatedly or via a scheduler
    import time
    while True:
        send_to_sqs()
        time.sleep(60)  # wait 1 minute before fetching again
