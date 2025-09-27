# streamlit_app/app.py
import streamlit as st
import boto3
from config import AWS_REGION, DYNAMODB_TABLE

# Connect to DynamoDB
dynamodb = boto3.resource("dynamodb", region_name=AWS_REGION)
table = dynamodb.Table(DYNAMODB_TABLE)

st.title("📈 Stock Market Dashboard")

# Fetch all items
response = table.scan()
items = response.get("Items", [])

if items:
    # Sort by Timestamp descending
    items = sorted(items, key=lambda x: x["Timestamp"], reverse=True)

    st.subheader("Latest Stock Data")
    st.table(items[:10])  # show latest 10 records
else:
    st.write("No stock data available yet.")

