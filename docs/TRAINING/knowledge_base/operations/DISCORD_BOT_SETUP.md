# Discord Bot Setup - Lessons Learned

> **Date:** 2026-02-11  
> **Context:** Setting up KLM V2 Discord multi-agent bot  
> **Status:** ✅ SUCCESS (Updated for Phase 2: Codebase-Aware Agents)

---

## Phase 2: Codebase-Aware Agents

### New Capabilities

All agents can now read and understand the codebase directly in Discord chat:

| Command | Description | Example |
|---------|-------------|---------|
| `read file <path>` | Read any file in project | `!opencode read file pyproject.toml` |
| `list files <dir>` | List directory contents | `!opencode list files backend` |
| `search <pattern>` | Search code for patterns | `!opencode search FastAPI` |
| `git status` | Show git status | `!opencode git status` |
| `git log` | Show recent commits | `!opencode git log` |
| `project info` | Show project structure | `!opencode project info` |
| `file tree` | Show project tree | `!opencode file tree` |

### How It Works

```
User message in Discord
        ↓
CodebaseAwareAgent.chat() detects codebase command
        ↓
CodebaseReader executes operation
        ↓
Result returned to user
```

### Files Involved

- `openrouter_connector.py` - CodebaseAwareAgent class extends OpenRouterAgent
- `codebase_agent.py` - CodebaseReader handles file operations
- `ai_bot.py` - Routes messages to agents

### Test Command

```bash
cd 30-Implementation/discord_bot
python test_integration.py
```

---

## The Problem

When setting up a Discord bot for automation, we encountered several challenges:

### Challenge 1: Encoding Issues
```
UnicodeEncodeError: 'charmap' codec can't encode character '\u2717'
```

**Root Cause:** Windows terminal uses `cp1252` encoding, not UTF-8.

**Solution:** Use ASCII characters or set UTF-8 encoding:
```python
# Bad (Windows)
print(f"  [✓] Success")

# Good (Cross-platform)
print("  [OK] Success")
print("  [X] Failed")
```

### Challenge 2: Bot Token Verification Failed

**Root Causes:**
1. Bot not added to server yet
2. Bot missing permissions
3. Using wrong token type

### Challenge 3: PowerShell Not Available

**Solution:** Use Python script instead, which works on all platforms.

---

## The "Aha" Moments

### 1. Always Test First
```
Before running full setup → Verify bot token first
```

### 2. OAuth2 Scopes Matter
```
bot ≠ bot + applications.commands
```

### 3. Administrator Permission Simplifies
```
Individual permissions vs Administrator
→ Start with Administrator, then restrict
```

### 4. Rate Limiting Happens
```
Discord limits: ~50 requests/second
→ Add delays (0.3-0.5s) between requests
```

---

## Correct Setup Flow

```
1. Create Application (Discord Developer Portal)
           ↓
2. Create Bot (Bot → Add Bot)
           ↓
3. Get Token (Copy & Save Securely)
           ↓
4. Generate OAuth URL (Scopes: bot + applications.commands)
           ↓
5. Add Bot to Server (Open OAuth URL → Select Server → Authorize)
           ↓
6. Verify Connection (Test API call)
           ↓
7. Run Setup Script
```

---

## Code Patterns That Work

### Async HTTP for Discord API
```python
import aiohttp

async def discord_request(method, url, data=None):
    headers = {"Authorization": f"Bot {TOKEN}"}
    async with aiohttp.ClientSession(headers=headers) as session:
        if method == "GET":
            async with session.get(url) as r: return r
        elif method == "POST":
            async with session.post(url, json=data) as r: return r
```

### Safe Print (Cross-platform)
```python
# Instead of special characters
print("[OK] Success")
print("[FAIL] Failed")
print("[*] Processing...")
```

### Rate Limit Handling
```python
async def create_role(session, guild_id, role_data):
    async with session.post(url, json=role_data) as r:
        if r.status == 429:  # Rate limited
            await asyncio.sleep(5)
            return await create_role(session, guild_id, role_data)
        return r
```

---

## Training Takeaways

| Lesson | When to Apply |
|--------|---------------|
| Test incrementally | Any automation setup |
| UTF-8 encoding | Windows + Python scripts |
| Rate limiting | Any API integration |
| OAuth scopes | Discord, GitHub, etc. |
| Document failures | Debugging later |

---

## Files Created

- `30-Implementation/discord_bot/setup.py` - Main setup script
- `30-Implementation/discord_bot/bot.py` - Discord bot
- `30-Implementation/discord_bot/requirements.txt` - Dependencies

---

## Commands Reference

```bash
# Install dependencies
pip install -r requirements.txt

# Run setup
python setup.py

# Run bot
python -m discord_bot.bot
```

---

## Related Documentation

- [Discord Developer Portal](https://discord.com/developers/applications)
- [discord.py Documentation](https://discordpy.readthedocs.io/)
- [Discord API Reference](https://discord.com/developers/docs/reference)

---

*"Every error is a learning opportunity."*
