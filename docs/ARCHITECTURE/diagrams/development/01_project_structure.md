# Project Structure

## Description
Complete project directory structure showing all components.

## Diagram

```mermaid
flowchart TB
    subgraph Root["📁 Project Root"]
        R1["README.md"]
        R2["CLAUDE.md"]
        R3["agent.md"]
        R4["QUICKSTART.md"]
        R5["DEPLOY.md"]
    end

    subgraph Agents["🤖 agents/"]
        A1["scout.py"]
        A2["linguist.py"]
        A3["composer.py"]
        A4["technician.py"]
        A5["cfo.py"]
        A6["vocal_coach.py"]
        A7["guardian.py"]
        A8["aokhmer_producer.py"]
        A9["mars_loop.py"]
    end

    subgraph SOPs["📋 sops/"]
        S1["orchestrator_sop.md"]
        S2["linguist_sop.md"]
        S3["composer_sop.md"]
        S4["technician_sop.md"]
        S5["cfo_sop.md"]
        S6["vocal_coach_sop.md"]
        S7["guardian_sop.md"]
        S8["librarian_sop.md"]
        S9["producer_sop.md"]
        S10["scout_sop.md"]
    end

    subgraph Workflows["⚙️ n8n/workflows/"]
        W1["content_ingestion.json"]
        W2["aokhmer_generation.json"]
        W3["practice_session.json"]
    end

    subgraph Infrastructure["🏗️ infrastructure/"]
        I1["llm_client.py"]
        I2["factories.py"]
        I3["chroma_client.py"]
        I4["self_healing.py"]
        I5["predictive_scaling.py"]
        I6["pricing_engine.py"]
        I7["churn_predictor.py"]
    end

    subgraph Database["💾 supabase/"]
        DB1["schema.sql"]
        DB2["migrations/"]
        DB3["functions/"]
    end

    Root --> Agents
    Root --> SOPs
    Root --> Workflows
    Root --> Infrastructure
    Root --> Database
```

## Key Directories

- **agents/**: 7-agent swarm implementation
- **sops/**: Standard Operating Procedures
- **workflows/**: n8n workflow definitions
- **infrastructure/**: Shared services and God Tier features
- **supabase/**: Database schema and functions
