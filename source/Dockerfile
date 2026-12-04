FROM python:3.11-slim AS builder
WORKDIR /hello
COPY requirements.txt .
RUN pip install --no-cache-dir --prefix=/install -r requirements.txt

FROM python:3.11-slim
ENV PYTHONUNBUFFERED=1 PYTHONDONTWRITEBYTECODE=1
WORKDIR /hello
COPY --from=builder /install /usr/local
COPY hello.py .
CMD ["python", "hello.py", "World"]
