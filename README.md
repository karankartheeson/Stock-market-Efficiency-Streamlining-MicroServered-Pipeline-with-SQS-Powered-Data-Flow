
# Stock Market Efficiency: Streamlining MicroServered Pipeline with SQS-Powered Data Flow

## Project Overview
This project implements a **real-time stock data processing pipeline** using AWS services and modern data engineering principles. The pipeline fetches stock data from Rapid API, queues it in **AWS SQS**, processes it with a **Lambda function**, and stores the required information in **DynamoDB**. The architecture ensures reliability, scalability, and real-time data availability for stock trading analysis.

## Technologies Used
- Python  
- REST API  
- AWS SQS  
- AWS Lambda  
- AWS DynamoDB  

## Introduction
In the ever-evolving landscape of stock trading, **real-time data** is critical. This project demonstrates a robust microservice-based pipeline designed to efficiently fetch, process, and store stock data for analysis.  

## System Architecture & Workflow
1. **REST API Endpoint**  
   - Connects to [Rapid API](https://latest-stock-price.p.rapidapi.com/price) to fetch real-time stock data every **1 minute**.  

2. **Python Script**  
   - Continuously calls the API every 1 second.  
   - Sends fetched data to **AWS SQS** for temporary storage.  

3. **AWS SQS Queue**  
   - Acts as a buffer, decoupling data ingestion from processing.  
   - Triggers the **Processor Lambda function** once 10 records accumulate.  

4. **AWS Lambda - Processor Function**  
   - Retrieves queued data from SQS.  
   - Filters data to retain only **stock price, high, and low**.  
   - Inserts the processed data into **DynamoDB** with timestamp.  

5. **DynamoDB Database**  
   - Stores the processed stock data along with the **date and time** of insertion.  
   - Supports incremental updates for ongoing analysis.  

## Benefits of the Architecture
- **Scalability:** Handles fluctuating data volumes efficiently using AWS managed services.  
- **Decoupling:** Ensures reliability by queuing data even during processing downtime.  
- **Efficient Resource Utilization:** Batch processing of data via Lambda optimizes server resources.  
- **Real-Time Updates:** Frequent API calls ensure up-to-date stock information for analysis.  


