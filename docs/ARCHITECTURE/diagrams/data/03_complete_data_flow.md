# Complete Data Flow

## Description
End-to-end data flow from input sources through processing to output and feedback.

## Diagram

```mermaid
flowchart TB
    subgraph Input["📥 Input Sources"]
        I1["YouTube URL"]
        I2["MP3 Upload"]
        I3["Raw Lyrics"]
        I4["User Audio"]
        I5["Generation Request"]
    end

    subgraph Ingestion["⚙️ Ingestion Layer"]
        IN1["Download/Extract"]
        IN2["Validate Format"]
        IN3["Queue for Processing"]
    end

    subgraph Processing["🔧 Processing Layer"]
        P1["Audio Transcription"]
        P2["Word Segmentation"]
        P3["IPA Generation"]
        P4["Translation"]
        P5["Romanization"]
        P6["Stem Separation"]
        P7["Timestamp Sync"]
        P8["Embedding Gen"]
    end

    subgraph Analysis["📊 Analysis Layer"]
        A1["Vocabulary Extraction"]
        A2["Grammar Analysis"]
        A3["Cultural Notes"]
        A4["Difficulty Scoring"]
        A5["Etymology Research"]
    end

    subgraph Storage["💾 Storage Layer"]
        S1["PostgreSQL"]
        S2["pgvector"]
        S3["Chroma"]
        S4["S3"]
        S5["Redis"]
    end

    subgraph Retrieval["🔍 Retrieval Layer"]
        R1["Semantic Search"]
        R2["Keyword Search"]
        R3["Hybrid RRF"]
        R4["Cache Lookup"]
    end

    subgraph Output["📤 Output"]
        O1["Web Player"]
        O2["Karaoke Mode"]
        O3["Practice Mode"]
        O4["Kids Mode"]
        O5["Tutor Mode"]
        O6["API Response"]
    end

    subgraph Feedback["🔄 Feedback Loop"]
        F1["User Progress"]
        F2["Phoneme Accuracy"]
        F3["Learning Analytics"]
        F4["Model Retraining"]
    end

    Input --> Ingestion --> Processing --> Analysis --> Storage
    Storage --> Retrieval --> Output
    Output --> Feedback --> Storage
```

## Flow Stages

### Input
Multiple entry points for content and user data.

### Ingestion
Validation and queuing of incoming data.

### Processing
8-step transformation pipeline.

### Analysis
AI-powered content analysis.

### Storage
Multi-database storage strategy.

### Retrieval
Hybrid search across vectors and keywords.

### Output
Multiple user-facing formats.

### Feedback
Learning loop improves system over time.
