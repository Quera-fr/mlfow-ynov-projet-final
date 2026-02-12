FROM python:3.13-slim

WORKDIR /app

RUN pip install fastmcp mlflow

COPY server-mcp.py .

CMD python server-mcp.py