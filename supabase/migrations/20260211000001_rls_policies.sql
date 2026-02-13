-- Migration: Row Level Security Policies
-- Created: 2026-02-11
-- Description: RLS policies for all tables

-- ============================================
-- PROFILES
-- ============================================

ALTER TABLE public.profiles ENABLE ROW LEVEL SECURITY;

-- Everyone can view profiles
CREATE POLICY "Profiles are viewable by everyone" 
ON public.profiles FOR SELECT 
TO PUBLIC 
USING (true);

-- Users can only update their own profile
CREATE POLICY "Users can update own profile" 
ON public.profiles FOR UPDATE 
USING (auth.uid() = id);

-- Only admins can delete profiles
CREATE POLICY "Only admins can delete profiles" 
ON public.profiles FOR DELETE 
USING (auth.jwt() ->> 'role' = 'admin');

-- ============================================
-- SONGS
-- ============================================

ALTER TABLE public.songs ENABLE ROW LEVEL SECURITY;

-- Published songs are viewable by everyone
CREATE POLICY "Published songs are viewable by everyone" 
ON public.songs FOR SELECT 
TO PUBLIC 
USING (is_published = true);

-- Admins can view all songs (including unpublished)
CREATE POLICY "Admins can view all songs" 
ON public.songs FOR SELECT 
USING (auth.jwt() ->> 'role' = 'admin');

-- Only admins can insert songs
CREATE POLICY "Only admins can insert songs" 
ON public.songs FOR INSERT 
WITH CHECK (
    auth.jwt() ->> 'role' = 'admin' OR 
    EXISTS (SELECT 1 FROM public.profiles WHERE id = auth.uid() AND role = 'admin')
);

-- Only admins can update songs
CREATE POLICY "Only admins can update songs" 
ON public.songs FOR UPDATE 
USING (
    auth.jwt() ->> 'role' = 'admin' OR 
    EXISTS (SELECT 1 FROM public.profiles WHERE id = auth.uid() AND role = 'admin')
);

-- Only admins can delete songs
CREATE POLICY "Only admins can delete songs" 
ON public.songs FOR DELETE 
USING (
    auth.jwt() ->> 'role' = 'admin' OR 
    EXISTS (SELECT 1 FROM public.profiles WHERE id = auth.uid() AND role = 'admin')
);

-- ============================================
-- VOCABULARY
-- ============================================

ALTER TABLE public.vocabulary ENABLE ROW LEVEL SECURITY;

-- Vocabulary is viewable by everyone (if parent song is published)
CREATE POLICY "Vocabulary is viewable by everyone" 
ON public.vocabulary FOR SELECT 
TO PUBLIC 
USING (
    EXISTS (
        SELECT 1 FROM public.songs 
        WHERE id = vocabulary.song_id AND is_published = true
    )
);

-- Admins can view all vocabulary
CREATE POLICY "Admins can view all vocabulary" 
ON public.vocabulary FOR SELECT 
USING (
    auth.jwt() ->> 'role' = 'admin' OR 
    EXISTS (SELECT 1 FROM public.profiles WHERE id = auth.uid() AND role = 'admin')
);

-- Only admins can modify vocabulary
CREATE POLICY "Only admins can modify vocabulary" 
ON public.vocabulary FOR ALL 
USING (
    auth.jwt() ->> 'role' = 'admin' OR 
    EXISTS (SELECT 1 FROM public.profiles WHERE id = auth.uid() AND role = 'admin')
);

-- ============================================
-- USER PROGRESS
-- ============================================

ALTER TABLE public.user_progress ENABLE ROW LEVEL SECURITY;

-- Users can only see their own progress
CREATE POLICY "Users can view own progress" 
ON public.user_progress FOR SELECT 
USING (auth.uid() = user_id);

-- Users can only modify their own progress
CREATE POLICY "Users can modify own progress" 
ON public.user_progress FOR ALL 
USING (auth.uid() = user_id);

-- ============================================
-- PRACTICE SESSIONS
-- ============================================

ALTER TABLE public.practice_sessions ENABLE ROW LEVEL SECURITY;

-- Users can only see their own practice sessions
CREATE POLICY "Users can view own practice sessions" 
ON public.practice_sessions FOR SELECT 
USING (auth.uid() = user_id);

-- Users can only create their own practice sessions
CREATE POLICY "Users can create own practice sessions" 
ON public.practice_sessions FOR INSERT 
WITH CHECK (auth.uid() = user_id);

-- Users can only update their own practice sessions
CREATE POLICY "Users can update own practice sessions" 
ON public.practice_sessions FOR UPDATE 
USING (auth.uid() = user_id);

-- ============================================
-- BOOKMARKS
-- ============================================

ALTER TABLE public.bookmarks ENABLE ROW LEVEL SECURITY;

-- Users can only see their own bookmarks
CREATE POLICY "Users can view own bookmarks" 
ON public.bookmarks FOR SELECT 
USING (auth.uid() = user_id);

-- Users can only modify their own bookmarks
CREATE POLICY "Users can modify own bookmarks" 
ON public.bookmarks FOR ALL 
USING (auth.uid() = user_id);

-- ============================================
-- SEARCH HISTORY
-- ============================================

ALTER TABLE public.search_history ENABLE ROW LEVEL SECURITY;

-- Users can only see their own search history
CREATE POLICY "Users can view own search history" 
ON public.search_history FOR SELECT 
USING (auth.uid() = user_id);

-- Users can only create their own search history
CREATE POLICY "Users can create own search history" 
ON public.search_history FOR INSERT 
WITH CHECK (auth.uid() = user_id);

-- Users can delete their own search history
CREATE POLICY "Users can delete own search history" 
ON public.search_history FOR DELETE 
USING (auth.uid() = user_id);

-- ============================================
-- SECURITY FUNCTIONS
-- ============================================

-- Function to check if user is admin
CREATE OR REPLACE FUNCTION public.is_admin(user_id UUID)
RETURNS BOOLEAN AS $$
BEGIN
    RETURN EXISTS (
        SELECT 1 FROM public.profiles 
        WHERE id = user_id AND role = 'admin'
    );
END;
$$ LANGUAGE plpgsql SECURITY DEFINER;

-- Function to get current user role
CREATE OR REPLACE FUNCTION public.get_user_role()
RETURNS TEXT AS $$
BEGIN
    RETURN (
        SELECT role FROM public.profiles 
        WHERE id = auth.uid()
    );
END;
$$ LANGUAGE plpgsql SECURITY DEFINER;

-- ============================================
-- AUDIT LOG
-- ============================================

-- Create audit log table
CREATE TABLE public.audit_log (
    id UUID DEFAULT uuid_generate_v4() PRIMARY KEY,
    table_name TEXT NOT NULL,
    record_id UUID,
    action TEXT NOT NULL CHECK (action IN ('INSERT', 'UPDATE', 'DELETE')),
    old_data JSONB,
    new_data JSONB,
    user_id UUID REFERENCES auth.users(id),
    created_at TIMESTAMPTZ DEFAULT NOW()
);

-- Enable RLS on audit log
ALTER TABLE public.audit_log ENABLE ROW LEVEL SECURITY;

-- Only admins can view audit logs
CREATE POLICY "Only admins can view audit logs" 
ON public.audit_log FOR SELECT 
USING (
    auth.jwt() ->> 'role' = 'admin' OR 
    EXISTS (SELECT 1 FROM public.profiles WHERE id = auth.uid() AND role = 'admin')
);

-- Create audit trigger function
CREATE OR REPLACE FUNCTION public.audit_trigger()
RETURNS TRIGGER AS $$
BEGIN
    IF TG_OP = 'DELETE' THEN
        INSERT INTO public.audit_log (table_name, record_id, action, old_data, user_id)
        VALUES (TG_TABLE_NAME, OLD.id, 'DELETE', to_jsonb(OLD), auth.uid());
        RETURN OLD;
    ELSIF TG_OP = 'UPDATE' THEN
        INSERT INTO public.audit_log (table_name, record_id, action, old_data, new_data, user_id)
        VALUES (TG_TABLE_NAME, NEW.id, 'UPDATE', to_jsonb(OLD), to_jsonb(NEW), auth.uid());
        RETURN NEW;
    ELSIF TG_OP = 'INSERT' THEN
        INSERT INTO public.audit_log (table_name, record_id, action, new_data, user_id)
        VALUES (TG_TABLE_NAME, NEW.id, 'INSERT', to_jsonb(NEW), auth.uid());
        RETURN NEW;
    END IF;
    RETURN NULL;
END;
$$ LANGUAGE plpgsql SECURITY DEFINER;

-- Add audit triggers to important tables
CREATE TRIGGER audit_songs
    AFTER INSERT OR UPDATE OR DELETE ON public.songs
    FOR EACH ROW EXECUTE FUNCTION public.audit_trigger();

CREATE TRIGGER audit_vocabulary
    AFTER INSERT OR UPDATE OR DELETE ON public.vocabulary
    FOR EACH ROW EXECUTE FUNCTION public.audit_trigger();

CREATE TRIGGER audit_profiles
    AFTER UPDATE OR DELETE ON public.profiles
    FOR EACH ROW EXECUTE FUNCTION public.audit_trigger();

-- ============================================
-- COMMENTS
-- ============================================

COMMENT ON TABLE public.audit_log IS 'Audit trail for data changes';
COMMENT ON FUNCTION public.is_admin IS 'Check if a user has admin role';
COMMENT ON FUNCTION public.get_user_role IS 'Get the current user role';
