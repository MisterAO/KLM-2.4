# Data Flow Architecture

## Description
Shows how data flows through ingestion, processing, storage, and retrieval layers.

## Diagram

```mermaid
flowchart TB
    subgraph Ingestion["📥 Data Ingestion"]
        I1["YouTube/MP3 Upload"]
        I2["Metadata Extraction"]
        I3["Audio Processing"]
        I4["Transcription"]
    end

    subgraph Processing["⚙️ Data Processing"]
        P1["Word Segmentation"]
        P2["IPA Generation"]
        P3["Translation"]
        P4["Embedding Generation"]
    end

    subgraph Storage["💾 Storage Layer"]
        S1["PostgreSQL<br/>Relational Data"]
        S2["pgvector<br/>Embeddings"]
        S3["Chroma<br/>Vector Search"]
        S4["Redis<br/>Hot Cache"]
        S5["S3<br/>Audio Files"]
    end

    subgraph Retrieval["🔍 Retrieval"]
        R1["Semantic Search"]
        R2["Keyword Search"]
        R3["Hybrid RRF"]
        R4["Cache Lookup"]
    end

    subgraph Analytics["📊 Analytics"]
        A1["ClickHouse<br/>Events"]
        A2["Grafana<br/>Dashboards"]
        A3["Prometheus<br/>Metrics"]
    end

    Ingestion --> Processing
    Processing --> Storage
    Storage --> Retrieval
    Storage --> Analytics
```

## Data Flow Stages

### 1. Ingestion Layer
- Accept YouTube URLs or MP3 uploads
- Extract metadata automatically
- Process raw audio files
- Generate initial transcriptions

### 2. Processing Layer
- Segment Khmer words using NLP
- Generate IPA (International Phonetic Alphabet)
- Translate to English
- Create vector embeddings for search

### 3. Storage Layer
- **PostgreSQL**: Relational data (songs, users, progress)
- **pgvector**: Vector embeddings for similarity search
- **Chroma**: Dedicated vector database for semantic search
- **Redis**: Hot cache for frequently accessed data
- **S3**: Audio file storage (original, instrumental, karaoke)

### 4. Retrieval Layer
- **Semantic Search**: Find songs by meaning/vibe
- **Keyword Search**: Exact text matching
- **Hybrid RRF**: Combined ranking algorithm
- **Cache Lookup**: Fast retrieval for popular content

### 5. Analytics Layer
- **ClickHouse**: Event streaming and analytics
- **Grafana**: Visualization dashboards
- **Prometheus**: System metrics

## Performance Optimizations

1. **Caching Strategy**: Redis for hot data, CDN for static assets
2. **Vector Search**: Chroma for fast semantic similarity
3. **Read Replicas**: PostgreSQL read replicas for scaling
4. **Batch Processing**: Queue-heavy operations for off-peak hours
