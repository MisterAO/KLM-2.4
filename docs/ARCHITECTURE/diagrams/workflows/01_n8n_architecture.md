# n8n Workflow Architecture

## Description
Visual workflow architecture showing trigger types and processing pipelines.

## Diagram

```mermaid
flowchart TB
    subgraph Triggers["🚀 Workflow Triggers"]
        T1["Webhook<br/>HTTP Request"]
        T2["Schedule<br/>Cron Job"]
        T3["Database<br/>Change Event"]
        T4["Telegram<br/>Bot Command"]
        T5["Manual<br/>Admin Trigger"]
    end

    subgraph ContentIngestion["🎵 Content Ingestion Pipeline"]
        CI1["Receive URL"]
        CI2["Validate Input"]
        CI3["Download Audio"]
        CI4["Transcribe<br/>Whisper"]
        CI5["Generate Timestamps"]
        CI6["Separate Stems"]
        CI7["Translate<br/>Linguist"]
        CI8["Generate IPA"]
        CI9["Create Embeddings"]
        CI10["Quality Check"]
        CI11["Store in DB"]
        
        CI1 --> CI2 --> CI3 --> CI4 --> CI5 --> CI6 --> CI7 --> CI8 --> CI9 --> CI10 --> CI11
    end

    subgraph AOKhmerGeneration["🎤 AOKhmer Generation Pipeline"]
        AO1["Select Theme"]
        AO2["Target Vocabulary"]
        AO3["Generate Lyrics"]
        AO4["Verify with Linguist"]
        AO5["Generate Music<br/>Udio/Suno"]
        AO6["Generate Cover Art"]
        AO7["Separate Stems"]
        AO8["Quality Check"]
        AO9["Publish"]
        
        AO1 --> AO2 --> AO3 --> AO4 --> AO5 --> AO6 --> AO7 --> AO8 --> AO9
    end

    subgraph PracticeSession["🎯 Practice Session Pipeline"]
        PS1["Receive Audio"]
        PS2["Transcribe User"]
        PS3["Phoneme Analysis"]
        PS4["Pitch Analysis"]
        PS5["Rhythm Analysis"]
        PS6["Generate Heatmap"]
        PS7["Create Feedback"]
        PS8["Update Progress"]
        
        PS1 --> PS2 --> PS3 --> PS4 --> PS5 --> PS6 --> PS7 --> PS8
    end

    subgraph DailyOperations["📅 Daily Operations"]
        DO1["Content Harvest<br/>06:00 UTC"]
        DO2["Cost Report<br/>00:00 UTC"]
        DO3["Cache Cleanup<br/>02:00 UTC"]
        DO4["Backup<br/>03:00 UTC"]
    end

    Triggers --> ContentIngestion
    Triggers --> AOKhmerGeneration
    Triggers --> PracticeSession
    Triggers --> DailyOperations
```

## Trigger Types

### Webhook
- HTTP requests from external systems
- Real-time content submission
- Payment webhooks

### Schedule
- Cron-based recurring jobs
- Daily content harvesting
- Periodic reports

### Database
- Change data capture events
- Row-level triggers
- Real-time updates

### Telegram
- Bot command handlers
- User interactions
- Admin notifications

### Manual
- Admin dashboard triggers
- Testing and debugging
- Emergency operations

## Pipeline Details

### Content Ingestion (11 steps)
Complete pipeline from URL to published song:
1. Receive and validate URL
2. Download audio from YouTube
3. Transcribe with Whisper
4. Generate word timestamps
5. Separate vocals/instrumental
6. Translate lyrics
7. Generate IPA
8. Create search embeddings
9. Quality verification
10. Store in database
11. Notify completion

### AOKhmer Generation (9 steps)
AI original song creation:
1. Select educational theme
2. Choose target vocabulary
3. Generate Khmer lyrics
4. Verify with Linguist Agent
5. Generate music (Udio/Suno)
6. Create cover artwork
7. Separate audio stems
8. Quality check
9. Publish to platform

### Practice Session (8 steps)
User pronunciation practice:
1. Receive user audio upload
2. Transcribe user's singing
3. Phoneme-level analysis
4. Pitch accuracy check
5. Rhythm/timing analysis
6. Generate heatmap visualization
7. Create personalized feedback
8. Update learning progress

### Daily Operations
Automated maintenance tasks:
- 06:00 UTC: Harvest new content
- 00:00 UTC: Generate cost reports
- 02:00 UTC: Clean expired cache
- 03:00 UTC: Database backups
