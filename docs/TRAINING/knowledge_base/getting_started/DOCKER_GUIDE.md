# Docker Desktop Guide for KLM V2

> **Purpose:** Set up and use Docker Desktop for local development  
> **Prerequisites:** Windows 10/11 or macOS  
> **Last Updated:** 2026-02-11

---

## What is Docker?

**Docker = Containerization**

Containers package your application with everything it needs:
- Code
- Dependencies
- Configuration
- Runtime

Think of it like a shipping container for software.

### Why We Use Docker for KLM V2

| Without Docker | With Docker |
|----------------|-------------|
| Can't run Supabase locally | Full Supabase stack locally |
| Database in cloud only | Local PostgreSQL |
| Online required | Works offline |
| Complex setup per machine | One-click start |

---

## Installation

### Step 1: Download Docker Desktop

1. Visit: https://www.docker.com/products/docker-desktop/
2. Download for Windows (or macOS)
3. Run the installer

### Step 2: Verify Installation

```bash
# Check Docker version
docker --version

# Expected output:
# Docker version 28.0.1, build 068a01e
```

### Step 3: Configure Resources

Docker Desktop → Settings → Resources:
- **CPUs:** 4+ recommended
- **Memory:** 4GB+ recommended  
- **Disk:** 20GB+ for images

---

## Docker Basics

### Essential Commands

| Command | Description |
|---------|-------------|
| `docker --version` | Check Docker is installed |
| `docker ps` | List running containers |
| `docker images` | List downloaded images |
| `docker pull <image>` | Download an image |
| `docker stop <container>` | Stop a container |
| `docker start <container>` | Start a container |

### Docker for KLM V2

| Command | Description |
|---------|-------------|
| `npx supabase start` | Start Supabase stack |
| `npx supabase stop` | Stop Supabase stack |
| `supabase db reset` | Reset local database |

---

## Troubleshooting Docker

### Problem: Docker Won't Start

**Symptoms:** Docker Desktop shows error or won't launch

**Solutions:**
1. Enable virtualization in BIOS
2. Restart computer
3. Reinstall Docker Desktop

### Problem: Containers Not Running

```bash
# Check Docker daemon
docker info

# If error: "Cannot connect to Docker daemon"
# → Start Docker Desktop application
```

### Problem: Out of Disk Space

```bash
# Clean up unused data
docker system prune -a
```

---

## Docker Concepts Explained

### Container vs Image

| Term | Definition | Example |
|------|------------|---------|
| **Image** | Read-only template | `supabase/postgres` |
| **Container** | Running instance of image | Your local database |

### Dockerfile

```dockerfile
# Example: Python app
FROM python:3.11
COPY . /app
RUN pip install -r /app/requirements.txt
CMD ["python", "/app/main.py"]
```

### docker-compose.yml

```yaml
version: '3.8'
services:
  postgres:
    image: postgres:15
    ports:
      - "5432:5432"
    environment:
      POSTGRES_PASSWORD: secret
```

---

## Next Steps

| Next | Document |
|------|----------|
| Run Supabase | [RUNNING_SUPABASE.md](../operations/RUNNING_SUPABASE.md) |
| Database Setup | [DATABASE_MIGRATIONS.md](../operations/DATABASE_MIGRATIONS.md) |
| Quick Start | [QUICK_START.md](../getting_started/QUICK_START.md) |

---

*Part of KLM V2 Knowledge Base*
