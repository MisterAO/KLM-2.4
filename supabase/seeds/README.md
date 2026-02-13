# Seed Data Documentation

> **Purpose:** Sample Khmer songs for development and demos  
> **Songs:** 5 classic songs from the Golden Age (1960s-1970s)  
> **Database:** Supabase local  

---

## 🎵 Songs Included

| # | Title | Artist | Era | Difficulty | Views |
|---|-------|--------|-----|-------------|--------|
| 1 | Champa Battambang | Sinn Sisamouth | 1960s | 2 | 1,523 |
| 2 | Saranam Nokor | Ros Serey Sothea | 1960s | 1 | 2,341 |
| 3 | Moni Mekar | Sinn Sisamouth | 1970s | 2 | 1,892 |
| 4 | Prom Tep Roat | Chhem Sour | 1960s | 3 | 1,456 |
| 5 | Chet Chet Chong | In Yamin | 1970s | 3 | 1,876 |

---

## 🎤 Artists

### Sinn Sisamouth (1935-1976)
- **Title:** "King of Khmer Music"
- **Era:** 1960s-1970s
- **Songs:** 1,000+ songs
- **Legacy:** Most famous Khmer singer-songwriter

### Ros Serey Sothea (1950-1980)
- **Title:** "Queen of Khmer Music"
- **Era:** 1960s-1970s
- **Songs:** 600+ songs
- **Legacy:** Known for powerful voice and emotional ballads

### Chhem Sour & In Yamin
- Other famous artists of the Golden Age
- Known for romantic ballads and patriotic songs

---

## 🎼 Song Details

### 1. Champa Battambang (1960s)
- **Genre:** Romantic
- **Difficulty:** 2
- **Context:** Tribute to Battambang city ("City of Flowers")
- **Theme:** Love for homeland and city

### 2. Saranam Nokor (1960s)
- **Genre:** Patriotic
- **Difficulty:** 1
- **Context:** Celebration of Cambodia
- **Theme:** Love for country

### 3. Moni Mekar (1970s)
- **Genre:** Romantic
- **Difficulty:** 2
- **Context:** Traditional gift of flower bracelet
- **Theme:** Romance and remembrance

### 4. Prom Tep Roat (1960s)
- **Genre:** Romantic Ballad
- **Difficulty:** 3
- **Context:** Moonlight imagery in Khmer poetry
- **Theme:** Love under moonlight

### 5. Chet Chet Chong (1970s)
- **Genre:** Ballad
- **Difficulty:** 3
- **Context:** Metaphor for falling in love
- **Theme:** Gradual, inevitable love

---

## 🚀 Usage

### Run with Supabase CLI
```bash
# Start Supabase
supabase start

# Run seed migrations
supabase db reset

# Or run just this file
psql postgresql://postgres:postgres@localhost:54322/postgres -f 20260211_sample_songs.sql
```

### Run with Docker
```bash
docker exec -it supabase-db psql -U postgres -d postgres -f /seeds/20260211_sample_songs.sql
```

---

## 📝 Notes

- All songs are from the "Golden Age" of Khmer music (1960s-1970s)
- Lyrics are simplified representations
- Real songs have more complex lyrics and poetic language
- Difficulty levels are approximations for learners

---

## 🎯 Learning Value

These songs are excellent for:
1. **Pronunciation practice** - Clear, classic Khmer
2. **Cultural context** - Understanding Khmer values
3. **Vocabulary** - Common words and phrases
4. **History** - Connection to Cambodia's heritage

---

## 🔗 Related

- **Database Schema:** `supabase/migrations/20260211000000_init.sql`
- **API Endpoints:** `backend/src/api/songs.py`
- **POC Roadmap:** `POC_ROADMAP.md`
