FROM python:3.13-slim

WORKDIR /app

RUN pip install streamlit langchain_mcp_adapters mcp

COPY app.py .

CMD streamlit run app.py --server.port $PORT