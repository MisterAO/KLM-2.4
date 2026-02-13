# Prefect Flow Architecture

## Description
Python-based workflow orchestration using Prefect for complex agent operations.

## Diagram

```mermaid
flowchart TB
    subgraph PrefectServer["🎯 Prefect Server"]
        PS["Prefect UI<br/>Port 4200"]
        PS -->|Manages| PA["Prefect Agent"]
    end

    subgraph Flows["📋 Production Flows"]
        F1["produce_khmer_content<br/>Main Production"]
        F2["daily_content_harvest<br/>Scheduled Discovery"]
        F3["weekly_performance_review<br/>Agent Optimization"]
        F4["generate_personalized_lesson<br/>User-Specific"]
        F5["batch_process_audio<br/>Bulk Operations"]
    end

    subgraph TaskExecution["⚡ Task Execution"]
        TE1["Docker Worker"]
        TE2["Kubernetes Job"]
        TE3["Local Process"]
    end

    subgraph StateManagement["💾 State Management"]
        SM1["PostgreSQL<br/>Flow State"]
        SM2["S3<br/>Artifacts"]
    end

    PA --> Flows
    Flows --> TaskExecution
    TaskExecution --> StateManagement
```

## Prefect Server

### UI (Port 4200)
- Web-based dashboard for flow management
- Real-time execution monitoring
- Historical run analytics

### Prefect Agent
- Executes scheduled and triggered flows
- Manages worker pools
- Handles task distribution

## Production Flows

### produce_khmer_content
Main content production pipeline:
- Orchestrates 7-agent swarm
- Manages parallel processing
- Tracks costs and quality

### daily_content_harvest
Scheduled discovery workflow:
- Runs at 06:00 UTC daily
- Searches YouTube for new content
- Validates and queues for processing

### weekly_performance_review
Agent optimization analysis:
- Runs every Sunday
- Analyzes agent performance
- Updates agent configurations
- Generates improvement recommendations

### generate_personalized_lesson
User-specific content creation:
- Adapts to user's learning level
- Selects appropriate vocabulary
- Generates practice exercises

### batch_process_audio
Bulk audio operations:
- Processes multiple files
- Parallel stem separation
- Batch transcription

## Task Execution

### Docker Worker
- Containerized task execution
- Isolated dependencies
- Scalable worker pools

### Kubernetes Job
- K8s-native task execution
- Auto-scaling based on queue
- Resource management

### Local Process
- Development and testing
- Quick iteration
- Debug-friendly

## State Management

### PostgreSQL
- Flow run states
- Task results
- Scheduling information

### S3
- Large artifacts (audio files)
- Model checkpoints
- Backup data
