# ============================================
# SECURITY-HARDENED DOCKERFILE
# HIPAA Compliant Healthcare Application
# ============================================

FROM python:3.11-slim-bullseye

LABEL maintainer="DevSecOps Team"
LABEL hipaa.compliant="true"
LABEL security.scan="trivy"

# Security: Create non-root user
RUN groupadd -r -g 10001 healthcareapp && \
    useradd -r -u 10001 -g healthcareapp -s /bin/false healthcareapp

WORKDIR /app

COPY app/requirements.txt .

# Security: Update, install, clean up in one layer
RUN apt-get update && \
    apt-get upgrade -y && \
    pip install --no-cache-dir --upgrade pip && \
    pip install --no-cache-dir -r requirements.txt && \
    apt-get clean && \
    rm -rf /var/lib/apt/lists/* /tmp/* /var/tmp/*

COPY app/ .

# Security: Set correct ownership
RUN chown -R healthcareapp:healthcareapp /app

# Security: Switch to non-root user
USER 10001

EXPOSE 5000

CMD ["gunicorn", "--bind", "0.0.0.0:5000", "--workers", "2", "--timeout", "60", "app:app"]
