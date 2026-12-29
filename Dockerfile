FROM python:3.12-slim

WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY src/ ./src/

ENV PORT=9090
ENV DB_DRIVER=psycopg
EXPOSE 9090

CMD ["python", "src/app.py"]
