# Agent Communication Flow

## Description
Sequence diagram showing how agents communicate during content ingestion workflow.

## Diagram

```mermaid
sequenceDiagram
    participant User
    participant Gateway
    participant Orchestrator
    participant Scout
    participant CFO
    participant Linguist
    participant Technician
    participant Librarian
    participant Guardian
    participant DB

    User->>Gateway: Submit YouTube URL
    Gateway->>Orchestrator: Route Request
    
    Orchestrator->>Scout: Analyze Content
    Scout->>Scout: Check Duplicates
    Scout->>Scout: Estimate Cost
    Scout-->>Orchestrator: Production Manifest
    
    Orchestrator->>CFO: Evaluate Budget
    CFO->>CFO: Calculate ROI
    CFO-->>Orchestrator: APPROVED ($3.50)
    
    par Audio Processing
        Orchestrator->>Technician: Process Audio
        Technician->>Technician: Transcribe (Whisper)
        Technician->>Technician: Generate Timestamps
        Technician->>Technician: Separate Stems
        Technician-->>Orchestrator: Audio Package
    and Linguistic Processing
        Orchestrator->>Linguist: Process Lyrics
        Linguist->>Linguist: Word Segmentation
        Linguist->>Linguist: IPA Generation
        Linguist->>Linguist: Translation
        Linguist->>Linguist: Vocabulary Extraction
        Linguist-->>Orchestrator: Linguistic Package
    end
    
    Orchestrator->>Librarian: Index Content
    Librarian->>Librarian: Generate Embeddings
    Librarian->>DB: Store Vectors
    
    Orchestrator->>Guardian: Quality Check
    Guardian->>Guardian: Cultural Verification
    Guardian->>Guardian: Technical QC
    Guardian-->>Orchestrator: PASS
    
    Orchestrator->>DB: Publish Content
    Orchestrator-->>User: Content Ready
```

## Workflow Steps

### 1. Content Submission
- User submits YouTube URL via Gateway
- Gateway routes request to Orchestrator

### 2. Content Analysis
- Orchestrator delegates to Scout Agent
- Scout checks for duplicates
- Scout estimates processing cost
- Returns Production Manifest

### 3. Budget Approval
- Orchestrator sends manifest to CFO Agent
- CFO calculates ROI
- Returns approval ($3.50 budget)

### 4. Parallel Processing

#### Audio Processing Track
- Technician Agent processes audio
- Uses Whisper for transcription
- Generates timestamps
- Separates stems (vocals/instrumental)
- Returns Audio Package

#### Linguistic Processing Track
- Linguist Agent processes lyrics
- Performs word segmentation
- Generates IPA (International Phonetic Alphabet)
- Translates to English
- Extracts vocabulary
- Returns Linguistic Package

### 5. Content Indexing
- Librarian Agent indexes content
- Generates embeddings for search
- Stores vectors in database

### 6. Quality Assurance
- Guardian Agent performs quality check
- Verifies cultural accuracy
- Technical quality control
- Returns PASS/FAIL

### 7. Publication
- Orchestrator publishes content to database
- Notifies user of completion

## Parallel Processing Benefits
- Reduces total processing time by ~40%
- Audio and linguistic tasks don't depend on each other
- Maximizes resource utilization
