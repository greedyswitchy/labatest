FROM python:3.11-slim
WORKDIR /app
COPY test123.py .
RUN pip install --no-cache-dir flask
CMD ["python", "test123.py"]
EXPOSE 5000
