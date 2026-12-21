FROM python:3.12-slim
WORKDIR /app
COPY . .
RUN pip install --no-cache-dir \
    --default-timeout=300 \
    --retries=10 \
    fastapi \
    joblib \
    numpy \
    pandas \
    scikit-learn==1.9.1 \
    uvicorn \
    python-dotenv
EXPOSE 8000
CMD ["uvicorn", "api.main:app", "--host", "0.0.0.0", "--port", "8000"]