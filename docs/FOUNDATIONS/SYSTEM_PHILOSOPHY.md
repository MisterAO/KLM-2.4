# 🏛️ System Philosophy & Axioms

## The Foundation of AOKhmer

**Mission:** "Preserve Culture. Automate Education. Generate Revenue."

---

## 📜 The Four Axioms

### 1. Zero-Rent Philosophy 💰
**Principle:** We pay for electricity (Local GPUs), not subscriptions (SaaS).

**Why:**
- SaaS costs compound exponentially with scale
- Local infrastructure is cheaper at volume
- No vendor lock-in
- Predictable costs

**Implementation:**
- Local GPU for AI processing
- Self-hosted databases (SQLite + ChromaDB)
- Open-source orchestration (Prefect)
- Minimize cloud API calls

---

### 2. Local Sovereignty 🏛️
**Principle:** The "Truth" lives in `master.db` (SQLite) on disk. The Cloud is just a backup.

**Why:**
- Data ownership
- Fast local queries
- Works offline
- Easy backups
- Simple migration

**Implementation:**
- SQLite as primary database
- ChromaDB for vectors (local)
- Cloud only for backups
- Git-tracked schema migrations

---

### 3. Agentic Quality 🤖
**Principle:** We use the **MARS Architecture** (Multi-Agent RAG System). Agents don't just work; they critique each other.

**Why:**
- Higher quality output
- Self-correction
- Cultural accuracy
- Reduced human review

**Implementation:**
- Listener Agent (transcription)
- Historian Agent (context research)
- Critic Agent (quality verification)
- Feedback loops between agents

**Example:**
```
Input: "Train of Tears" in 1960s Cambodian song

Listener: Transcribes literally
Historian: Searches cultural database
Critic: "Wait, 'Train' doesn't make sense in 1960s Cambodia. 
        Probably 'Rain of Tears' (correct Khmer idiom)"

Output: "Rain of Tears" with cultural context
```

---

### 4. Mullet Strategy 🎸
**Principle:** Business in the front (Fourthwall Store), Party in the back (Solara Free App).

**Why:**
- Free tier builds audience
- Premium tier generates revenue
- Clear value ladder
- Community before monetization

**Implementation:**
- **Front (Business):** Fourthwall merch store, subscriptions
- **Back (Party):** Free Solara app, community content
- Conversion path: Free → Premium → Merch

---

## 🎯 Success Metrics

We measure success by:

1. **Cultural Impact**
   - Songs preserved
   - Users learning Khmer
   - Cultural accuracy score

2. **Technical Excellence**
   - Cost per song < $0.50
   - Uptime > 99%
   - API response < 100ms

3. **Business Sustainability**
   - Revenue > Costs
   - User growth > 10% MoM
   - CAC < LTV/3

---

## 🔗 Related Documentation

- **Architecture:** [../20-Architecture/system-overview.md](../20-Architecture/system-overview.md)
- **MARS System:** [./MARS_ARCHITECTURE.md](./MARS_ARCHITECTURE.md)
- **Implementation:** [../30-Implementation/](../30-Implementation/)

---

**Remember:** These axioms guide all technical decisions. When in doubt, return to these principles.
