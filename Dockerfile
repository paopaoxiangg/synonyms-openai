# ---- Base Image ----
FROM python:3.11-slim

# ---- Environment Variables ----
ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    ENV=staging

# ---- Set Working Directory ----
WORKDIR /app

# ---- Install OS dependencies (optional for OpenAI/Elastic) ----
RUN apt-get update && apt-get install -y \
    build-essential \
    curl \
    && rm -rf /var/lib/apt/lists/*

# ---- Install Python Dependencies ----
COPY requirements.txt .
RUN pip install --upgrade pip
RUN pip install -r requirements.txt

# ---- Copy Application Code ----
COPY . .

# ---- Expose FastAPI Port ----
EXPOSE 8000

# ---- Run the Application ----
CMD ["uvicorn", "src.main:app", "--host", "0.0.0.0", "--port", "8000"]
