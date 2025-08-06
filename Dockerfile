FROM python:3.11-slim

WORKDIR /app

# Install system dependencies for PDF/image parsing
RUN apt-get update && apt-get install -y \
    poppler-utils \
    tesseract-ocr \
    libtesseract-dev \
    libreoffice --no-install-recommends \
    && rm -rf /var/lib/apt/lists/*

# Copy Python dependencies
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Install unstructured with local support
RUN pip install --no-cache-dir "unstructured[local-inference,pdf]"

# Copy all application files
COPY . .

# Ensure directories exist
RUN mkdir -p /app/data /app/logs

# Expose Streamlit port
EXPOSE 8501

# Default command (will be overridden in docker-compose)
CMD ["streamlit", "run", "ui.py", "--server.port=8501", "--server.address=0.0.0.0"]
