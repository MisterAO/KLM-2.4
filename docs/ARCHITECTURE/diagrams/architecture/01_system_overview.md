# System Architecture - High-Level Overview

## Description
High-level system architecture showing all layers from users to infrastructure.

## Diagram

```mermaid
flowchart TB
    subgraph Users["👥 User Layer"]
        U1["🎵 Learners<br/>Practice & Learn"]
        U2["👶 Kids Mode<br/>Gamified Education"]
        U3["🎤 Karaoke Mode<br/>Performance"]
        U4["👨‍🏫 Tutor Mode<br/>Deep Analysis"]
        U5["🏫 Schools<br/>B2B Education"]
    end

    subgraph Frontend["📱 Frontend Layer"]
        F1["Next.js Web App<br/>React + Tailwind"]
        F2["React Native<br/>iOS & Android"]
        F3["Telegram Bot<br/>Quick Access"]
        F4["Admin Dashboard<br/>Operations"]
    end

    subgraph Gateway["🌐 API Gateway"]
        G1["CloudFlare<br/>CDN + WAF"]
        G2["Kong/AWS ALB<br/>Load Balancing"]
        G3["Rate Limiter<br/>100 req/min free"]
        G4["Auth Service<br/>Supabase Auth"]
    end

    subgraph Orchestration["🎯 Orchestration Layer"]
        O1["Orchestrator Agent<br/>Route & Coordinate"]
        O2["n8n Workflows<br/>Visual Automation"]
        O3["Prefect<br/>Python Flows"]
        O4["Event Bus<br/>Redis Pub/Sub"]
    end

    subgraph Agents["🤖 7-Agent Swarm"]
        direction TB
        
        subgraph CoreAgents["Core Agents"]
            A1["🔍 Scout<br/>Discovery"]
            A2["🗣️ Linguist<br/>Translation & IPA"]
            A3["🎼 Composer<br/>Creative Direction"]
            A4["⚙️ Technician<br/>Audio Processing"]
        end
        
        subgraph SupportAgents["Support Agents"]
            A5["📚 Librarian<br/>RAG & Search"]
            A6["💰 CFO<br/>Cost Control"]
            A7["🎤 Vocal Coach<br/>Pronunciation"]
            A8["🛡️ Guardian<br/>Quality Control"]
        end
        
        subgraph MARS["🔄 MARS Loop"]
            M1["PLAN"]
            M2["ACT"]
            M3["REFLECT"]
            M4["SEARCH"]
            M5["ADAPT"]
        end
    end

    subgraph DataLayer["💾 Data Layer"]
        D1["Supabase<br/>PostgreSQL + pgvector"]
        D2["Chroma<br/>Vector Database"]
        D3["Redis<br/>Cache & Sessions"]
        D4["S3/CloudFront<br/>Audio Storage"]
        D5["ClickHouse<br/>Analytics"]
    end

    subgraph External["🔗 External APIs"]
        E1["OpenAI/Anthropic<br/>LLM"]
        E2["Google Gemini<br/>Transcription"]
        E3["ElevenLabs<br/>TTS"]
        E4["Replicate/Udio<br/>Music Gen"]
        E5["YouTube<br/>Content Source"]
    end

    subgraph Monetization["💰 Monetization"]
        MO1["RevenueCat<br/>Subscriptions"]
        MO2["Fourthwall<br/>Merchandise"]
        MO3["DistroKid<br/>Music Distribution"]
        MO4["Stripe<br/>Payments"]
    end

    Users --> Frontend
    Frontend --> Gateway
    Gateway --> Orchestration
    Orchestration --> Agents
    Agents --> DataLayer
    Agents --> External
    Frontend --> Monetization
```

## Key Components

### User Layer
- **Learners**: Primary users practicing Khmer songs
- **Kids Mode**: Gamified education interface
- **Karaoke Mode**: Performance and scoring
- **Tutor Mode**: Deep linguistic analysis
- **Schools**: B2B education platform

### Frontend Layer
- Next.js web application
- React Native mobile apps
- Telegram bot for quick access
- Admin dashboard for operations

### API Gateway
- CloudFlare for CDN and WAF
- Kong/AWS ALB for load balancing
- Rate limiting (100 req/min free tier)
- Supabase authentication

### Orchestration Layer
- Orchestrator Agent for routing
- n8n for visual workflow automation
- Prefect for Python flows
- Redis Pub/Sub event bus

### 7-Agent Swarm
- **Core Agents**: Scout, Linguist, Composer, Technician
- **Support Agents**: Librarian, CFO, Vocal Coach, Guardian
- **MARS Loop**: Self-improvement cycle

### Data Layer
- Supabase (PostgreSQL + pgvector)
- Chroma vector database
- Redis for cache and sessions
- S3/CloudFront for audio storage
- ClickHouse for analytics

### External APIs
- LLM providers (OpenAI, Anthropic)
- Google Gemini for transcription
- ElevenLabs for TTS
- Replicate/Udio for music generation
- YouTube for content source

### Monetization
- RevenueCat for subscriptions
- Fourthwall for merchandise
- DistroKid for music distribution
- Stripe for payments
