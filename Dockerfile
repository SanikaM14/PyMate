# Use Python 3.11 slim base image
FROM python:3.11-slim

# Install system dependencies for Tkinter and GUI support
RUN apt-get update && apt-get install -y \
    python3-tk \
    x11-apps \
    && rm -rf /var/lib/apt/lists/*

# Set up work directory
WORKDIR /app

# Copy dependency specifications and install them
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy runner and source directory
COPY main.py .
COPY src/ ./src/

# Environment variable default to connect to host display server
ENV DISPLAY=:0

# Command to run the chess game
CMD ["python", "main.py"]
