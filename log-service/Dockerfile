FROM python:3.10

WORKDIR /app

# ✅ Copy only log-service files
COPY log-service/ .

# (optional if needed later)
COPY shared/ ./shared

RUN pip install --no-cache-dir -r requirements.txt

CMD ["python", "app.py"]