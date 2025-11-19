# Stage 1: Builder
# ==========================================
FROM python:3.12-slim AS builder

ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1

WORKDIR /app

# Create a virtual environment to keep dependencies isolated
RUN python -m venv /opt/venv
# Add the venv to PATH so we use its pip
ENV PATH="/opt/venv/bin:$PATH"

# Copy requirements and install dependencies
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt


# Stage 2: Runner
# ==========================================
FROM python:3.12-slim AS runner

WORKDIR /app

# Security: Create a non-root user and group
RUN addgroup --system --gid 1001 appgroup && \
    adduser --system --uid 1001 --gid 1001 --no-create-home appuser


# Install only runtime dependencies
RUN apt-get update && apt-get install -y --no-install-recommends \
    curl \
    && rm -rf /var/lib/apt/lists/*

# Copy the virtual environment from the builder stage
COPY --from=builder /opt/venv /opt/venv

# Enable the virtual environment in this stage
ENV PATH="/opt/venv/bin:$PATH"

COPY app.py .

# Switch to the non-root user
USER appuser

EXPOSE 5001

# Run the application with 4 workers
CMD ["gunicorn", "-w", "4", "-b", "0.0.0.0:5001", "app:app"]
