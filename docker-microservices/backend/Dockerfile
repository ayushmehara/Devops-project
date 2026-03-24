# backend/Dockerfile
# Start from a base Python image (like a pre-built kitchen)
FROM python:3.11-slim

# Set the working directory inside the container
WORKDIR /app

# Copy requirements first (Docker caches this layer — faster rebuilds)
COPY requirements.txt .
RUN pip install -r requirements.txt

# Copy the rest of your code
COPY . .

# Tell Docker which port this app runs on
EXPOSE 5000

# The command to start your app
CMD ["python", "app.py"]