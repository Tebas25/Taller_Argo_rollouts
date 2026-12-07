FROM python:3.12-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY main.py .

ARG APP_VERSION=v1
ARG APP_COLOR=blue
ENV APP_VERSION=$APP_VERSION
ENV APP_COLOR=$APP_COLOR

EXPOSE 8000
CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]