# Lightweight Python image
FROM python:3.13-slim

# Working directory
WORKDIR /app

# Python configuration
ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1

# Install dependencies
COPY requirements.txt .

RUN pip install --no-cache-dir -r requirements.txt

# Copy application files
COPY . .

# Application port
EXPOSE 5000

# Apply migrations and start Flask with Gunicorn
CMD ["sh", "-c", "python -m flask --app app db upgrade && exec gunicorn --bind 0.0.0.0:5000 --workers 2 app:app"]