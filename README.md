# PySpark Sales Data Analysis Application

This repository contains a simple PySpark application that processes sales data, sorts items by sales, captures the highest-earning items, filters high-volume products, and exports the data. The entire environment is containerized using Docker.

## Project Structure
* `data/sales.csv`: Source sales dataset.
* `app.py`: PySpark script containing logic for transformations and actions.
* `Dockerfile`: Container environment setup with Java, Python, and PySpark.

## Prerequisites
* Docker installed on your machine.

## How to Build and Run Locally

1. **Build the Docker Image:**
   ```bash
   docker build -t pyspark-sales-app .