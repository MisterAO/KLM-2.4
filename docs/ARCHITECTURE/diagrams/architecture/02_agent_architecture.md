# Agent Architecture Detail

## Description
Detailed view of the 7-agent swarm architecture showing command layer, orchestrator, agent registry, and shared services.

## Diagram

```mermaid
flowchart TB
    subgraph Command["🎮 Command Layer"]
        C1["Human Operator"]
        C2["Scheduled Tasks"]
        C3["Webhooks"]
        C4["System Events"]
    end

    subgraph Orchestrator["🎯 Orchestrator Agent<br/>Claude 3.7 Sonnet"]
        OR1["Intent Classification"]
        OR2["Context Management"]
        OR3["Agent Routing"]
        OR4["Error Recovery"]
        OR5["State Machine"]
    end

    subgraph AgentRegistry["📋 Agent Registry"]
        direction TB
        
        AG1["🔍 Scout Agent<br/>Gemini 1.5 Flash + DeepSeek"]
        AG2["🗣️ Linguist Agent<br/>Qwen 2.5 72B"]
        AG3["🎼 Composer Agent<br/>Claude 3.5 Sonnet"]
        AG4["⚙️ Technician Agent<br/>Whisper + Librosa"]
        AG5["📚 Librarian Agent<br/>pgvector + Chroma"]
        AG6["💰 CFO Agent<br/>Claude 3.7 + Custom Logic"]
        AG7["🎤 Vocal Coach Agent<br/>Whisper + Phoneme Analysis"]
        AG8["🛡️ Guardian Agent<br/>Claude 3.7 + Rules"]
    end

    subgraph AgentCapabilities["🛠️ Agent Capabilities"]
        AC1["Content Discovery"]
        AC2["Translation & IPA"]
        AC3["Creative Direction"]
        AC4["Audio Processing"]
        AC5["Vector Search"]
        AC6["Budget Management"]
        AC7["Pronunciation Feedback"]
        AC8["Quality Assurance"]
    end

    subgraph SharedServices["🔧 Shared Services"]
        SS1["LLM Client<br/>OpenRouter"]
        SS2["Embedding Service<br/>Gemini"]
        SS3["Cache Layer<br/>Redis"]
        SS4["Event Bus<br/>Redis Pub/Sub"]
        SS5["Object Storage<br/>S3"]
    end

    Command --> Orchestrator
    Orchestrator --> AgentRegistry
    AgentRegistry --> AgentCapabilities
    AgentRegistry --> SharedServices
```

## Agent Details

### 🔍 Scout Agent
- **Models**: Gemini 1.5 Flash + DeepSeek
- **Purpose**: Content discovery and analysis

### 🗣️ Linguist Agent
- **Models**: Qwen 2.5 72B
- **Purpose**: Translation and IPA generation

### 🎼 Composer Agent
- **Models**: Claude 3.5 Sonnet
- **Purpose**: Creative direction and content strategy

### ⚙️ Technician Agent
- **Tools**: Whisper + Librosa
- **Purpose**: Audio processing and transcription

### 📚 Librarian Agent
- **Tools**: pgvector + Chroma
- **Purpose**: RAG and vector search

### 💰 CFO Agent
- **Models**: Claude 3.7 + Custom Logic
- **Purpose**: Budget management and cost optimization

### 🎤 Vocal Coach Agent
- **Tools**: Whisper + Phoneme Analysis
- **Purpose**: Pronunciation feedback and scoring

### 🛡️ Guardian Agent
- **Models**: Claude 3.7 + Rules
- **Purpose**: Quality assurance and cultural verification

## Orchestrator Functions

1. **Intent Classification**: Understanding user requests
2. **Context Management**: Maintaining conversation state
3. **Agent Routing**: Directing tasks to appropriate agents
4. **Error Recovery**: Handling failures gracefully
5. **State Machine**: Managing workflow progression
