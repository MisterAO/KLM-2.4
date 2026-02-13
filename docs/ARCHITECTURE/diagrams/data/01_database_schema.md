# Database Schema (ER Diagram)

## Description
Complete entity-relationship diagram showing all database tables and their relationships.

## Diagram

```mermaid
erDiagram
    USERS ||--o{ USER_PROGRESS : tracks
    USERS ||--o{ PRACTICE_SESSIONS : performs
    USERS ||--o{ SUBSCRIPTIONS : has
    USERS ||--o{ USER_ACHIEVEMENTS : earns
    USERS ||--o{ LEADERBOARD_ENTRIES : scores

    SONGS ||--o{ LYRICS : contains
    SONGS ||--o{ LYRIC_LINES : has_lines
    SONGS ||--o{ VOCABULARY : teaches
    SONGS ||--o{ PRACTICE_SESSIONS : practiced_in
    SONGS ||--o{ SONG_EMBEDDINGS : vectorized
    SONGS ||--o{ SONG_CULTURAL_NOTES : explains

    LYRICS ||--o{ LYRIC_LINES : contains
    LYRIC_LINES ||--o{ PHONEMES : has_phonemes
    LYRIC_LINES ||--o{ WORD_TIMINGS : syncs

    PRACTICE_SESSIONS ||--o{ PHONEME_ATTEMPTS : records
    PRACTICE_SESSIONS ||--o{ PITCH_ANALYSIS : analyzes
    PRACTICE_SESSIONS ||--o{ RHYTHM_ANALYSIS : analyzes

    VOCABULARY ||--o{ ETYMOLOGY : traces
    VOCABULARY ||--o{ VOCAB_EXAMPLES : demonstrates

    AOKHMER_SONGS ||--o{ AOKHMER_LYRICS : generates
    AOKHMER_SONGS ||--o{ AOKHMER_STEMS : produces
    AOKHMER_SONGS ||--o{ TARGET_VOCABULARY : embeds

    COST_LOGS ||--o{ AGENT_OPERATIONS : tracks
    COST_LOGS ||--o{ API_CALLS : monitors

    USERS {
        uuid id PK
        string email
        string revenuecat_id
        string display_name
        string native_language
        string khmer_level
        jsonb learning_goals
        string subscription_tier
        timestamp created_at
        timestamp last_active
    }

    SONGS {
        uuid id PK
        string title_khmer
        string title_english
        string artist
        string album
        string genre
        string era
        boolean is_original
        boolean is_cover
        string license_status
        string audio_url
        string instrumental_url
        string karaoke_url
        jsonb stems
        integer duration_seconds
        integer bpm
        string musical_key
        integer difficulty_level
        text lyrics_khmer
        text lyrics_english
        text lyrics_romanized
        text lyrics_ipa
        vector embedding
        decimal generation_cost_usd
        integer play_count
        integer like_count
        timestamp created_at
    }

    LYRICS {
        uuid id PK
        uuid song_id FK
        text content_khmer
        text content_ipa
        text content_english
        text romanization
        jsonb word_segmentation
        timestamp created_at
    }

    LYRIC_LINES {
        uuid id PK
        uuid song_id FK
        integer line_number
        string text_khmer
        string text_english
        string text_romanized
        string text_ipa
        float start_time
        float end_time
        vector embedding
        jsonb words
    }

    VOCABULARY {
        uuid id PK
        string word_khmer
        string word_romanized
        string word_ipa
        string part_of_speech
        text definition_english
        text definition_khmer
        integer difficulty_level
        string frequency_rating
        string register
        text etymology
        text cultural_notes
        jsonb example_sentences
        jsonb related_words
        vector embedding
    }

    PRACTICE_SESSIONS {
        uuid id PK
        uuid user_id FK
        uuid song_id FK
        string mode
        float overall_score
        jsonb phoneme_scores
        jsonb pitch_analysis
        jsonb rhythm_analysis
        jsonb feedback
        jsonb heatmap_data
        timestamp created_at
    }

    USER_PROGRESS {
        uuid id PK
        uuid user_id FK
        uuid song_id FK
        float completion_percentage
        float pronunciation_score
        integer times_practiced
        timestamp last_practiced
        jsonb mastered_vocabulary
        jsonb struggling_phonemes
    }

    COST_LOGS {
        uuid id PK
        timestamp timestamp
        string agent_name
        string operation
        string model_used
        integer input_tokens
        integer output_tokens
        decimal cost_usd
        string request_id
        boolean cache_hit
    }

    SUBSCRIPTIONS {
        uuid id PK
        uuid user_id FK
        string plan_type
        string revenuecat_id
        string stripe_subscription_id
        timestamp started_at
        timestamp expires_at
        boolean is_active
        jsonb metadata
    }

    AOKHMER_SONGS {
        uuid id PK
        string title_khmer
        string title_english
        string theme
        string era_style
        integer difficulty_level
        jsonb target_vocabulary
        string audio_url
        string instrumental_url
        string cover_art_url
        jsonb stems
        decimal generation_cost
        boolean is_published
    }
```

## Table Descriptions

### Core Tables

#### USERS
Primary user accounts table with profile information and subscription details.

#### SONGS
Master song table containing metadata, lyrics in multiple formats, and processing status.

#### LYRICS
Full lyrics content with segmentation data.

#### LYRIC_LINES
Individual lines with timestamps and word-level data for karaoke sync.

### Educational Tables

#### VOCABULARY
Dictionary of Khmer words with definitions, IPA, and etymology.

#### PRACTICE_SESSIONS
User practice attempts with phoneme-level scoring and feedback.

#### USER_PROGRESS
Learning progress tracking per song per user.

### Business Tables

#### SUBSCRIPTIONS
RevenueCat subscription data linked to users.

#### COST_LOGS
Detailed cost tracking for AI operations and API calls.

### Original Content Tables

#### AOKHMER_SONGS
AI-generated original songs with metadata.

## Key Relationships

- One user has many practice sessions
- One song has many lyric lines
- Practice sessions link users to songs
- Vocabulary words can appear in multiple songs
- Cost logs track all AI agent operations
