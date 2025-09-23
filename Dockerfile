# Image Python légère
FROM python:3.11-slim

# Répertoires & dépendances
WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Code et assets (index.html, style.css, server.py, etc.)
COPY . .

# Port applicatif
EXPOSE 5000

# Lancement
CMD ["python", "server.py"]
