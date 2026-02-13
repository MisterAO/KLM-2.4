# Master System Diagram

## Description
Complete system overview showing all layers from users to infrastructure with color-coded components.

## Diagram

```mermaid
flowchart TB
    subgraph Legend["📖 Legend"]
        direction LR
        L1["🟦 User-Facing"]
        L2["🟩 Processing"]
        L3["🟨 Data"]
        L4["🟥 External"]
        L5["🟪 Infrastructure"]
    end

    subgraph Users["🟦 User Ecosystem"]
        U1["Web App Users"]
        U2["Mobile App Users"]
        U3["Telegram Bot Users"]
        U4["Admin Users"]
        U5["API Consumers"]
    end

    subgraph Frontend["🟦 Frontend Layer"]
        F1["Next.js Web"]
        F2["React Native"]
        F3["Telegram Bot"]
        F4["Admin Dashboard"]
    end

    subgraph Gateway["🟪 Edge and Gateway"]
        G1["CloudFlare"]
        G2["AWS ALB"]
        G3["Kong Gateway"]
        G4["Rate Limiter"]
    end

    subgraph Orchestration["🟩 Orchestration"]
        O1["Orchestrator Agent"]
        O2["n8n"]
        O3["Prefect"]
        O4["Event Bus"]
        O5["Scheduler"]
    end

    subgraph AgentSwarm["🟩 7-Agent Swarm"]
        A1["Scout"]
        A2["Linguist"]
        A3["Composer"]
        A4["Technician"]
        A5["Librarian"]
        A6["CFO"]
        A7["Vocal Coach"]
        A8["Guardian"]
        M1["MARS Loop"]
    end

    subgraph GodTier["🟩 God Tier Features"]
        GT1["Auto-SOP Generator"]
        GT2["Self-Healing Workflows"]
        GT3["Predictive Scaling"]
        GT4["AI-Driven Pricing"]
        GT5["Churn Prediction"]
    end

    subgraph DataLayer["🟨 Data Layer"]
        D1["Supabase"]
        D2["Chroma"]
        D3["Redis"]
        D4["S3"]
        D5["ClickHouse"]
    end

    subgraph External["🟥 External APIs"]
        E1["OpenAI"]
        E2["Anthropic"]
        E3["Google"]
        E4["ElevenLabs"]
        E5["Replicate"]
        E6["Udio/Suno"]
        E7["YouTube"]
        E8["LALAL.AI"]
    end

    subgraph Monetization["🟦 Monetization"]
        MO1["RevenueCat"]
        MO2["Fourthwall"]
        MO3["DistroKid"]
        MO4["Stripe"]
    end

    subgraph Infrastructure["🟪 Infrastructure"]
        I1["Kubernetes"]
        I2["Docker"]
        I3["Terraform"]
        I4["GitHub Actions"]
    end

    subgraph Monitoring["🟪 Observability"]
        MON1["Prometheus"]
        MON2["Grafana"]
        MON3["Loki"]
        MON4["Jaeger"]
        MON5["PagerDuty"]
    end

    Users --> Frontend
    Frontend --> Gateway
    Gateway --> Orchestration
    Orchestration --> AgentSwarm
    Orchestration --> GodTier
    AgentSwarm --> DataLayer
    AgentSwarm --> External
    Frontend --> Monetization
    Orchestration --> Infrastructure
    Infrastructure --> Monitoring
    DataLayer --> Monitoring
```

## Color Coding

- **🟦 Blue**: User-facing components
- **🟩 Green**: Processing and logic
- **🟨 Yellow**: Data storage
- **🟥 Red**: External APIs
- **🟪 Purple**: Infrastructure
