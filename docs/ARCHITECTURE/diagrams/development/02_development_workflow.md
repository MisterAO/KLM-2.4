# Development Workflow

## Description
Git-based development workflow from feature branch to production.

## Diagram

```mermaid
flowchart LR
    subgraph LocalDev["💻 Local Development"]
        L1["git checkout -b feature/name"]
        L2["make dev"]
        L3["make test"]
        L4["git commit -m 'feat: ...'"]
    end

    subgraph CICD["🔄 CI/CD"]
        C1["GitHub Actions"]
        C2["Build Images"]
        C3["Security Scan"]
    end

    subgraph Staging["🧪 Staging"]
        S1["Auto-Deploy"]
        S2["Integration Tests"]
    end

    subgraph Prod["🚀 Production"]
        P1["Canary 10%"]
        P2["Full Rollout"]
    end

    LocalDev --> CICD --> Staging --> Prod
```

## Workflow Steps

### 1. Local Development
```bash
# Create feature branch
git checkout -b feature/new-feature

# Start local environment
make dev

# Run tests
make test

# Commit changes
git commit -m "feat: add new feature"
```

### 2. CI/CD Pipeline
- Automated testing
- Docker image builds
- Security vulnerability scans

### 3. Staging
- Automatic deployment
- Integration testing
- E2E browser tests

### 4. Production
- Canary deployment (10% traffic)
- Smoke tests
- Full rollout if healthy
