-- Migration: Initial schema setup
-- Created: 2026-02-11
-- Description: Core tables for AOKhmer with RLS and pgvector support

-- Enable necessary extensions
CREATE EXTENSION IF NOT EXISTS "uuid-ossp";
CREATE EXTENSION IF NOT EXISTS vector;

-- ============================================
-- CORE TABLES
-- ============================================

-- Extended user profiles
CREATE TABLE public.profiles (
    id UUID REFERENCES auth.users(id) PRIMARY KEY,
    username TEXT UNIQUE,
    display_name TEXT,
    avatar_url TEXT,
    role TEXT DEFAULT 'user' CHECK (role IN ('user', 'admin', 'moderator')),
    preferences JSONB DEFAULT '{}',
    learning_level INTEGER DEFAULT 1 CHECK (learning_level BETWEEN 1 AND 5),
    native_language TEXT DEFAULT 'en',
    created_at TIMESTAMPTZ DEFAULT NOW(),
    updated_at TIMESTAMPTZ DEFAULT NOW()
);

-- Songs (core learning content)
CREATE TABLE public.songs (
    id UUID DEFAULT uuid_generate_v4() PRIMARY KEY,
    title TEXT NOT NULL,
    title_khmer TEXT,
    artist TEXT,
    artist_khmer TEXT,
    lyrics TEXT,
    lyrics_khmer TEXT,
    pronunciation_guide JSONB DEFAULT '[]',
    word_by_word JSONB DEFAULT '[]',
    meaning_overview TEXT,
    cultural_context TEXT,
    era TEXT, -- e.g., '1960s', 'Golden Age'
    genre TEXT,
    difficulty_level INTEGER CHECK (difficulty_level BETWEEN 1 AND 5),
    
    -- Media
    audio_url TEXT,
    video_url TEXT,
    cover_art_url TEXT,
    duration_seconds INTEGER,
    
    -- AI/Vector
    lyrics_embedding VECTOR(1536),
    context_embedding VECTOR(1536),
    
    -- Metadata
    is_published BOOLEAN DEFAULT false,
    view_count INTEGER DEFAULT 0,
    created_by UUID REFERENCES auth.users(id),
    created_at TIMESTAMPTZ DEFAULT NOW(),
    updated_at TIMESTAMPTZ DEFAULT NOW(),
    published_at TIMESTAMPTZ
);

-- Vocabulary extracted from songs
CREATE TABLE public.vocabulary (
    id UUID DEFAULT uuid_generate_v4() PRIMARY KEY,
    song_id UUID REFERENCES public.songs(id) ON DELETE CASCADE,
    
    -- Word data
    khmer_word TEXT NOT NULL,
    khmer_script TEXT,
    pronunciation TEXT,
    part_of_speech TEXT,
    
    -- Translations
    english_translation TEXT,
    french_translation TEXT,
    alternative_meanings JSONB DEFAULT '[]',
    
    -- Context
    example_sentence TEXT,
    example_translation TEXT,
    difficulty_level INTEGER CHECK (difficulty_level BETWEEN 1 AND 5),
    
    -- AI/Search
    embedding VECTOR(1536),
    
    -- Metadata
    created_at TIMESTAMPTZ DEFAULT NOW(),
    updated_at TIMESTAMPTZ DEFAULT NOW()
);

-- User learning progress
CREATE TABLE public.user_progress (
    id UUID DEFAULT uuid_generate_v4() PRIMARY KEY,
    user_id UUID REFERENCES auth.users(id) ON DELETE CASCADE,
    song_id UUID REFERENCES public.songs(id) ON DELETE CASCADE,
    
    -- Progress tracking
    status TEXT DEFAULT 'not_started' 
        CHECK (status IN ('not_started', 'learning', 'practicing', 'mastered')),
    completion_percentage INTEGER DEFAULT 0 
        CHECK (completion_percentage BETWEEN 0 AND 100),
    
    -- Practice stats
    practice_count INTEGER DEFAULT 0,
    total_practice_time_seconds INTEGER DEFAULT 0,
    last_practiced_at TIMESTAMPTZ,
    
    -- Performance
    accuracy_score FLOAT CHECK (accuracy_score BETWEEN 0 AND 100),
    pronunciation_score FLOAT CHECK (pronunciation_score BETWEEN 0 AND 100),
    
    -- Timestamps
    started_at TIMESTAMPTZ,
    mastered_at TIMESTAMPTZ,
    created_at TIMESTAMPTZ DEFAULT NOW(),
    updated_at TIMESTAMPTZ DEFAULT NOW(),
    
    UNIQUE(user_id, song_id)
);

-- User practice sessions
CREATE TABLE public.practice_sessions (
    id UUID DEFAULT uuid_generate_v4() PRIMARY KEY,
    user_id UUID REFERENCES auth.users(id) ON DELETE CASCADE,
    song_id UUID REFERENCES public.songs(id) ON DELETE CASCADE,
    
    -- Session details
    session_type TEXT CHECK (session_type IN (
        'listening', 'reading', 'pronunciation', 'vocabulary', 'full'
    )),
    duration_seconds INTEGER,
    
    -- Performance
    score FLOAT CHECK (score BETWEEN 0 AND 100),
    accuracy_percentage FLOAT,
    mistakes_count INTEGER DEFAULT 0,
    
    -- Data
    recording_url TEXT,
    feedback JSONB DEFAULT '{}',
    
    created_at TIMESTAMPTZ DEFAULT NOW()
);

-- Bookmarks/Favorites
CREATE TABLE public.bookmarks (
    id UUID DEFAULT uuid_generate_v4() PRIMARY KEY,
    user_id UUID REFERENCES auth.users(id) ON DELETE CASCADE,
    song_id UUID REFERENCES public.songs(id) ON DELETE CASCADE,
    bookmark_type TEXT DEFAULT 'favorite' 
        CHECK (bookmark_type IN ('favorite', 'study_later', 'mastered')),
    notes TEXT,
    created_at TIMESTAMPTZ DEFAULT NOW(),
    
    UNIQUE(user_id, song_id, bookmark_type)
);

-- Search/query history for personalization
CREATE TABLE public.search_history (
    id UUID DEFAULT uuid_generate_v4() PRIMARY KEY,
    user_id UUID REFERENCES auth.users(id) ON DELETE CASCADE,
    query TEXT NOT NULL,
    query_embedding VECTOR(1536),
    results_count INTEGER,
    clicked_song_ids UUID[],
    created_at TIMESTAMPTZ DEFAULT NOW()
);

-- ============================================
-- INDEXES
-- ============================================

-- Performance indexes
CREATE INDEX idx_songs_era ON public.songs(era);
CREATE INDEX idx_songs_difficulty ON public.songs(difficulty_level);
CREATE INDEX idx_songs_genre ON public.songs(genre);
CREATE INDEX idx_songs_published ON public.songs(is_published, published_at);

CREATE INDEX idx_vocabulary_song ON public.vocabulary(song_id);
CREATE INDEX idx_vocabulary_difficulty ON public.vocabulary(difficulty_level);
CREATE INDEX idx_vocabulary_pos ON public.vocabulary(part_of_speech);

CREATE INDEX idx_user_progress_user ON public.user_progress(user_id);
CREATE INDEX idx_user_progress_song ON public.user_progress(song_id);
CREATE INDEX idx_user_progress_status ON public.user_progress(user_id, status);

CREATE INDEX idx_practice_sessions_user ON public.practice_sessions(user_id);
CREATE INDEX idx_practice_sessions_song ON public.practice_sessions(song_id);
CREATE INDEX idx_practice_sessions_date ON public.practice_sessions(created_at);

-- Vector indexes (for similarity search)
CREATE INDEX idx_songs_lyrics_embedding ON public.songs 
    USING ivfflat (lyrics_embedding vector_cosine_ops);
    
CREATE INDEX idx_songs_context_embedding ON public.songs 
    USING ivfflat (context_embedding vector_cosine_ops);
    
CREATE INDEX idx_vocabulary_embedding ON public.vocabulary 
    USING ivfflat (embedding vector_cosine_ops);
    
CREATE INDEX idx_search_history_embedding ON public.search_history 
    USING ivfflat (query_embedding vector_cosine_ops);

-- ============================================
-- TRIGGERS
-- ============================================

-- Auto-update updated_at timestamp
CREATE OR REPLACE FUNCTION update_updated_at_column()
RETURNS TRIGGER AS $$
BEGIN
    NEW.updated_at = NOW();
    RETURN NEW;
END;
$$ language 'plpgsql';

CREATE TRIGGER update_profiles_updated_at 
    BEFORE UPDATE ON public.profiles 
    FOR EACH ROW EXECUTE FUNCTION update_updated_at_column();

CREATE TRIGGER update_songs_updated_at 
    BEFORE UPDATE ON public.songs 
    FOR EACH ROW EXECUTE FUNCTION update_updated_at_column();

CREATE TRIGGER update_vocabulary_updated_at 
    BEFORE UPDATE ON public.vocabulary 
    FOR EACH ROW EXECUTE FUNCTION update_updated_at_column();

CREATE TRIGGER update_user_progress_updated_at 
    BEFORE UPDATE ON public.user_progress 
    FOR EACH ROW EXECUTE FUNCTION update_updated_at_column();

-- Auto-create profile on user signup
CREATE OR REPLACE FUNCTION public.handle_new_user()
RETURNS TRIGGER AS $$
BEGIN
    INSERT INTO public.profiles (id, username, display_name)
    VALUES (
        NEW.id, 
        NEW.email, 
        split_part(NEW.email, '@', 1)
    );
    RETURN NEW;
END;
$$ LANGUAGE plpgsql SECURITY DEFINER;

CREATE TRIGGER on_auth_user_created
    AFTER INSERT ON auth.users
    FOR EACH ROW EXECUTE FUNCTION public.handle_new_user();

-- Increment song view count
CREATE OR REPLACE FUNCTION increment_song_view(p_song_id UUID)
RETURNS void AS $$
BEGIN
    UPDATE public.songs 
    SET view_count = view_count + 1 
    WHERE id = p_song_id;
END;
$$ LANGUAGE plpgsql SECURITY DEFINER;

-- ============================================
-- COMMENTS
-- ============================================

COMMENT ON TABLE public.songs IS 'Khmer songs with lyrics, translations, and embeddings';
COMMENT ON TABLE public.vocabulary IS 'Vocabulary extracted from songs with definitions';
COMMENT ON TABLE public.user_progress IS 'User learning progress for each song';
COMMENT ON TABLE public.practice_sessions IS 'Individual practice session records';
COMMENT ON COLUMN public.songs.lyrics_embedding IS 'Vector embedding for semantic search';
COMMENT ON COLUMN public.vocabulary.embedding IS 'Vector embedding for word similarity';
