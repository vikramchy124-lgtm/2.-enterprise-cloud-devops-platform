FROM python:3.13-slim

WORKDIR /app

ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1

# Update system packages to receive security fixes
RUN apt-get update && apt-get upgrade -y \
    && apt-get clean \
    && rm -rf /var/lib/apt/lists/*

COPY requirements.txt .

RUN pip install --no-cache-dir -r requirements.txt \
    && pip install --no-cache-dir --upgrade pip "setuptools>=78.1.1" \
    && if [ -f /usr/local/lib/python3.13/site-packages/pip/_vendor/bom.cdx.json ]; then rm /usr/local/lib/python3.13/site-packages/pip/_vendor/bom.cdx.json; fi
COPY . .

EXPOSE 5000


CMD ["gunicorn", "--bind", "0.0.0.0:5000", "--workers", "2", "app:app"]