FROM python:3.10

WORKDIR /app

COPY ai-service/ .

COPY shared/ ./shared

RUN pip install --no-cache-dir -r requirements.txt

CMD ["python", "consumer.py"]