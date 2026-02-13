# DATABASE_OPTIMIZATION.md

## **QUERIES THAT FLY**

**SOP ID:** INF-DB-001  
**Version:** 1.0.0  
**Classification:** PERFORMANCE CRITICAL  
**Owner:** Technician Agent  
**Review Cycle:** Monthly

---

## 🎯 PURPOSE

Optimize KhmerLyricsMastery database for speed and scale.

**Success Metrics:**
- Average query time: < 20ms
- P99 query time: < 100ms
- Slow queries: < 0.1%
- Handle 10,000+ concurrent users

---

## 🚀 PHASE 1: INDEXING

### **Step 1.1: Essential Indexes**

```sql
-- Songs table
CREATE INDEX idx_songs_artist ON songs(artist);
CREATE INDEX idx_songs_genre ON songs(genre);
CREATE INDEX idx_songs_created_at ON songs(created_at DESC);
CREATE INDEX idx_songs_status ON songs(status) WHERE status = 'published';

-- Users table
CREATE INDEX idx_users_email ON users(email);
CREATE INDEX idx_users_role ON users(role);

-- Revenue tracking
CREATE INDEX idx_revenue_date ON revenue_tracking(date DESC);
CREATE INDEX idx_revenue_song ON revenue_tracking(song_id);

-- Activity logs
CREATE INDEX idx_activity_user ON activity_logs(user_id);
CREATE INDEX idx_activity_created_at ON activity_logs(created_at DESC);
```

### **Step 1.2: Query Analysis**

```sql
-- Find slow queries
SELECT query, mean_exec_time, calls
FROM pg_stat_statements
ORDER BY mean_exec_time DESC
LIMIT 10;

-- Check index usage
SELECT tablename, indexname, idx_scan
FROM pg_stat_user_indexes
ORDER BY idx_scan DESC;
```

---

## 🚀 PHASE 2: QUERY OPTIMIZATION

### **Step 2.1: N+1 Problem Fix**

```python
# BEFORE: N+1 queries (BAD)
songs = await supabase.table('songs').select('*').execute()
for song in songs.data:
    artist = await supabase.table('artists').select('*').eq('id', song['artist_id']).execute()
    # N+1 queries!

# AFTER: Single query with join (GOOD)
songs_with_artists = await supabase.table('songs').select(
    '*, artists(*)'
).execute()
```

### **Step 2.2: Pagination**

```python
# Efficient pagination with cursor
def get_songs_paginated(cursor=None, limit=50):
    query = supabase.table('songs').select('*').order('created_at', desc=True).limit(limit)
    
    if cursor:
        query = query.lt('created_at', cursor)
    
    return query.execute()
```

### **Step 2.3: Batch Operations**

```python
# Batch insert for better performance
async def batch_insert_songs(songs: list):
    # Insert 100 at a time
    batch_size = 100
    for i in range(0, len(songs), batch_size):
        batch = songs[i:i+batch_size]
        await supabase.table('songs').insert(batch).execute()
```

---

## 🚀 PHASE 3: CONNECTION POOLING

```python
# SQLAlchemy connection pooling
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

engine = create_engine(
    DATABASE_URL,
    pool_size=20,           # Base connections
    max_overflow=40,        # Extra connections under load
    pool_timeout=30,        # Wait time for connection
    pool_recycle=1800,      # Recycle connections every 30 min
    pool_pre_ping=True      # Verify connections before use
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
```

---

## 🚀 PHASE 4: MONITORING

```sql
-- Enable query monitoring
CREATE EXTENSION IF NOT EXISTS pg_stat_statements;

-- View slow queries
SELECT query, calls, total_exec_time, mean_exec_time
FROM pg_stat_statements
ORDER BY mean_exec_time DESC
LIMIT 20;
```

---

**Fast queries = Happy users. Optimize continuously.**
