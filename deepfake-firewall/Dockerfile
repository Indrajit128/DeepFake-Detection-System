# Dockerfile for TrustChain Deepfake Firewall
FROM python:3.10
WORKDIR /app
COPY requirements.txt ./
RUN pip install -r requirements.txt
COPY backend/ ./backend/
COPY database/ ./database/
CMD ["uvicorn", "backend.main:app", "--host", "0.0.0.0", "--port", "8000"]
