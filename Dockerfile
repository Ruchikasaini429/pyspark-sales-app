# Use an official lightweight Python image
FROM python:3.11-slim

# Set environment variables to prevent Python from writing pyc files and buffering stdout
ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1

RUN apt-get update && apt-get install -y --no-install-recommends \
    openjdk-21-jre-headless \
    curl \
    && apt-get clean \
    && rm -rf /var/lib/apt/lists/*

ENV JAVA_HOME=/usr/lib/jvm/java-21-openjdk-amd64

# Set the working directory inside the container
WORKDIR /app

# Install PySpark via pip
RUN pip install --no-cache-dir pyspark

# Copy the application code and data into the container
COPY app.py .
COPY data/ ./data/

# Run the PySpark application when the container starts
CMD ["python", "app.py"]