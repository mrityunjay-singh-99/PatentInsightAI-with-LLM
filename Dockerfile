# Use Python base image
FROM python:3.10.18-slim

# Set working directory 
WORKDIR /app

# Copy only requirements 
COPY requirements.txt .

# Upgrade pip and install dependencies
RUN pip install --upgrade pip && \
    pip install --no-cache-dir -r requirements.txt

# Copy all remaining files
COPY . .

# Expose FastAPI's default port
EXPOSE 8000

# Run the FastAPI app using Uvicorn
CMD ["uvicorn", "app:app", "--host", "0.0.0.0", "--port", "8000"]
