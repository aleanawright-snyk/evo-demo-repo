FROM python:3.15.3-slim

WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

ENV MODEL_PROVIDER=anthropic
ENV DEFAULT_MODEL=claude-3-5-sonnet-20241022

CMD ["python", "agents/research_agent.py"]
