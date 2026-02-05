FROM python:3.11-slim
RUN pip install --no-cache-dir flask prometheus-flask-exporter python-json-logger redis psycopg2-binary scikit-learn numpy
COPY src/ /app/src/
WORKDIR /app
CMD ["python", "-m", "src.main"]
