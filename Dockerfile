FROM python:3.12-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY app.py .
USER 10001
CMD ["gunicorn","-w","2","--threads","4","-b","0.0.0.0:8080","app:app"]
