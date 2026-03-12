FROM python:3.11-slim

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

# Default command runs all agents (used by Railway cron jobs)
CMD ["python", "agents.py"]
