FROM python:99.99.99-slim

WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY src/ ./src/

ENV PORT=8000
EXPOSE 8000

CMD ["python", "src/app.py"]
