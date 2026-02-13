# CI_CD_PIPELINE.md

## **SHIPPING WITHOUT FEAR**

**SOP ID:** INF-CICD-001
**Version:** 1.0.0
**Classification:** CRITICAL
**Owner:** Technician Agent
**Review Cycle:** Monthly

---

## 🎯 PURPOSE

Automate deployment pipeline for zero-downtime releases.

**Success Metrics:**
- Deployment frequency: Multiple times per day
- Lead time: < 1 hour from commit to production
- Change failure rate: < 5%
- MTTR: < 1 hour

---

## 🚀 PHASE 1: GITHUB ACTIONS SETUP

### Repo Baseline (KLM V2)

- This repo uses `pyproject.toml` (editable install) rather than `requirements.txt`.
- Python requirement is `>=3.11`.
- Baseline CI workflow is implemented at `.github/workflows/ci.yml`.

**Standard CI commands (local parity):**
```bash
pip install -e ".[dev]"
ruff check backend/src
mypy backend/src
pytest backend/tests -v
```

### **Step 1.1: Create Workflow**

**Implemented (KLM V2):** `.github/workflows/ci.yml`

This workflow:
- Installs dependencies with `pip install -e ".[dev]"`
- Runs `ruff`, `mypy`, and `pytest`
- Uploads `pytest.xml` as an artifact

**Why artifacts matter for MARS self-healing:**
- Test results/logs can be consumed by the self-healing loop to classify failures and route remediation.

**.github/workflows/deploy.yml:**
```yaml
name: Deploy Pipeline

on:
  push:
    branches: [main, develop]
  pull_request:
    branches: [main]

jobs:
  test:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v3

      - name: Setup Python
        uses: actions/setup-python@v4
        with:
          python-version: '3.10'

      - name: Install dependencies
        run: |
          pip install -r requirements.txt
          pip install pytest pytest-cov

      - name: Run tests
        run: pytest --cov=src --cov-report=xml

      - name: Upload coverage
        uses: codecov/codecov-action@v3

  security:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v3

      - name: Run security scan
        uses: securecodewarrior/github-action-add-sarif@v1

      - name: Check secrets
        uses: trufflesecurity/trufflehog@main

  deploy-staging:
    needs: [test, security]
    if: github.ref == 'refs/heads/develop'
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v3

      - name: Deploy to staging
        run: |
          echo "Deploying to staging..."
          # Add deployment commands

      - name: Run smoke tests
        run: |
          pytest tests/smoke/ -v

  deploy-production:
    needs: [test, security]
    if: github.ref == 'refs/heads/main'
    runs-on: ubuntu-latest
    environment: production
    steps:
      - uses: actions/checkout@v3

      - name: Deploy to production
        run: |
          echo "Deploying to production..."
          # Add deployment commands

      - name: Verify deployment
        run: |
          curl -f https://khmerlyricsmastery.com/health || exit 1

      - name: Notify team
        uses: slackapi/slack-github-action@v1
        with:
          payload: |
            {
              "text": "✅ Production deployment successful!"
            }
```

---

## 🚀 PHASE 2: DOCKER CONTAINERIZATION

### **Step 2.1: Dockerfile**

```dockerfile
# Dockerfile
FROM python:3.10-slim

WORKDIR /app

# Install system dependencies
RUN apt-get update && apt-get install -y \
    gcc \
    postgresql-client \
    && rm -rf /var/lib/apt/lists/*

# Install Python dependencies
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy application
COPY . .

# Run as non-root user
RUN useradd -m appuser && chown -R appuser:appuser /app
USER appuser

# Health check
HEALTHCHECK --interval=30s --timeout=30s --start-period=5s --retries=3 \
    CMD curl -f http://localhost:8000/health || exit 1

EXPOSE 8000

CMD ["gunicorn", "-w", "4", "-b", "0.0.0.0:8000", "app:app"]
```

### **Step 2.2: Docker Compose**

```yaml
# docker-compose.yml
version: '3.8'

services:
  app:
    build: .
    ports:
      - "8000:8000"
    environment:
      - DATABASE_URL=${DATABASE_URL}
      - REDIS_URL=${REDIS_URL}
    depends_on:
      - redis
      - db
    restart: unless-stopped
    deploy:
      replicas: 2
      resources:
        limits:
          cpus: '0.5'
          memory: 512M

  redis:
    image: redis:7-alpine
    restart: unless-stopped
    volumes:
      - redis_data:/data

  db:
    image: postgres:15
    environment:
      - POSTGRES_DB=klm
      - POSTGRES_USER=klm
      - POSTGRES_PASSWORD=${DB_PASSWORD}
    volumes:
      - postgres_data:/var/lib/postgresql/data
    restart: unless-stopped

volumes:
  redis_data:
  postgres_data:
```

---

## 🚀 PHASE 3: ZERO-DOWNTIME DEPLOYMENT

```bash
#!/bin/bash
# deploy.sh - Zero-downtime deployment

set -e

echo "Starting zero-downtime deployment..."

# Build new image
docker-compose build app

# Start new containers alongside old ones
docker-compose up -d --no-deps --scale app=4 app

# Wait for health checks
sleep 10

# Verify new containers are healthy
NEW_CONTAINERS=$(docker-compose ps -q app | tail -n 2)
for container in $NEW_CONTAINERS; do
    if ! docker inspect --format='{{.State.Health.Status}}' $container | grep -q "healthy"; then
        echo "New container $container is not healthy!"
        # Rollback
        docker-compose up -d --no-deps --scale app=2 app
        exit 1
    fi
done

# Remove old containers
OLD_CONTAINERS=$(docker-compose ps -q app | head -n -2)
docker stop $OLD_CONTAINERS
docker rm $OLD_CONTAINERS

# Scale back to 2 containers
docker-compose up -d --no-deps --scale app=2 app

echo "✅ Deployment complete!"
```

---

## 🚀 PHASE 4: ROLLBACK STRATEGY

```bash
#!/bin/bash
# rollback.sh - Emergency rollback

PREVIOUS_VERSION=$1

echo "Rolling back to version: $PREVIOUS_VERSION"

# Pull previous image
docker pull khmerlyricsmastery/app:$PREVIOUS_VERSION

# Update docker-compose to use previous version
sed -i "s/image: .*/image: khmerlyricsmastery\/app:$PREVIOUS_VERSION/" docker-compose.yml

# Restart with previous version
docker-compose up -d

# Verify rollback
sleep 5
curl -f http://localhost:8000/health || {
    echo "Rollback failed!"
    exit 1
}

echo "✅ Rollback complete!"
```

---

**Ship fast, ship safe. Every commit to production in < 1 hour.**
