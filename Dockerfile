FROM python:3-slim

COPY requirements.dev.txt ./
RUN pip install --no-cache-dir pylint coverage -r requirements.dev.txt
