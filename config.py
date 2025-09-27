# producer/config.py
import os

RAPIDAPI_HOST = os.getenv("RAPIDAPI_HOST")
RAPIDAPI_KEY = os.getenv("RAPIDAPI_KEY")  # put your RapidAPI key in env
SQS_QUEUE_URL = os.getenv("SQS_QUEUE_URL")  # SQS queue URL from console
AWS_REGION = os.getenv("AWS_REGION")
DYNAMODB_TABLE = os.getenv("DYNAMODB_TABLE", "StockData")  # default table name


# Simple validation
if not RAPIDAPI_KEY:
    raise EnvironmentError("RAPIDAPI_KEY missing in environment variables")
if not SQS_QUEUE_URL:
    raise EnvironmentError("SQS_QUEUE_URL missing in environment variables")
