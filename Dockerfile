FROM python:3.12-slim

WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt \
    && groupadd --gid 10001 appuser \
    && useradd --uid 10001 --gid 10001 --no-create-home appuser

COPY src/ ./src/

ENV PORT=9090
ENV PYTHONDONTWRITEBYTECODE=1
EXPOSE 9090

USER 10001:10001

CMD ["python", "src/app.py"]