# KLM V2 Discord Server - Quick Setup (Channels Already Created)
# Run this script to create roles, permissions, topics, and welcome message

Write-Host "════════════════════════════════════════════════════════════" -ForegroundColor Cyan
Write-Host "     KLM V2 Discord - Quick Setup" -ForegroundColor Cyan
Write-Host "════════════════════════════════════════════════════════════" -ForegroundColor Cyan
Write-Host ""

# ============================================
# STEP 1: GET USER INPUT
# ============================================

$botToken = Read-Host "Enter your Discord Bot Token"
$guildId = Read-Host "Enter your Discord Server ID"

if ([string]::IsNullOrWhiteSpace($botToken)) {
    Write-Host "[✗] Bot token is required!" -ForegroundColor Red
    exit 1
}

$headers = @{"Authorization" = "Bot $botToken"; "Content-Type" = "application/json"}

# ============================================
# STEP 2: CREATE ROLES
# ============================================

Write-Host ""
Write-Host "════════════════════════════════════════════════════════════" -ForegroundColor Cyan
Write-Host "     CREATING ROLES..." -ForegroundColor Cyan
Write-Host "════════════════════════════════════════════════════════════" -ForegroundColor Cyan

$roles = @(
    @{ Name = "OpenCode"; Color = "5865F2"; Permissions = "0x0000000000000807" },
    @{ Name = "Molt"; Color = "57F287"; Permissions = "0x0000000000400000" },
    @{ Name = "Creative"; Color = "EB459E"; Permissions = "0x0000000000400000" },
    @{ Name = "BizDev"; Color = "FEE75C"; Permissions = "0x0000000000400000" },
    @{ Name = "Historian"; Color = "95A5A6"; Permissions = "0x0000000000400000" },
    @{ Name = "Guardian"; Color = "ED4245"; Permissions = "0x0000000000000807" },
    @{ Name = "PM-Agent"; Color = "9B59B6"; Permissions = "0x0000000000000807" },
    @{ Name = "AI Agent"; Color = "3498DB"; Permissions = "0x0000000000000807" },
    @{ Name = "Technician"; Color = "1ABC9C"; Permissions = "0x0000000000000807" },
    @{ Name = "Analyst"; Color = "E91E63"; Permissions = "0x0000000000400000" }
)

foreach ($role in $roles) {
    $url = "https://discord.com/api/v10/guilds/$guildId/roles"
    $body = @{ name = $role.Name; color = $role.Color; permissions = $role.Permissions } | ConvertTo-Json -Compress
    
    try {
        Invoke-RestMethod -Uri $url -Method Post -Headers $headers -Body $body | Out-Null
        Write-Host "[✓] Role created: $($role.Name)" -ForegroundColor Green
        Start-Sleep -Milliseconds 500
    } catch {
        Write-Host "[!] Role skipped or rate limited: $($role.Name)" -ForegroundColor Yellow
    }
}

# ============================================
# STEP 3: SET CHANNEL TOPICS
# ============================================

Write-Host ""
Write-Host "════════════════════════════════════════════════════════════" -ForegroundColor Cyan
Write-Host "     SETTING CHANNEL TOPICS..." -ForegroundColor Cyan
Write-Host "════════════════════════════════════════════════════════════" -ForegroundColor Cyan

# Get all channels
$allChannels = Invoke-RestMethod -Uri "https://discord.com/api/v10/guilds/$guildId/channels" -Method Get -Headers $headers

# Define topics for each channel
$topics = @{
    "welcome" = "👋 Welcome to KLM V2 AI Agent Hub! Start here."
    "announcements" = "📢 Important updates and announcements."
    "rules" = "📋 Server rules and guidelines."
    "documentation-links" = "🔗 Quick links to all KLM V2 documentation."
    
    "💻-opencode" = "🤖 OpenCode (AGT-002) - Backend, API, Infrastructure"
    "🎵-molt" = "🎵 Molt (AGT-001) - Content processing, song management"
    "📚-historian" = "📚 Historian (AGT-005) - Documentation, knowledge base"
    "🎨-creative" = "🎨 Creative (AGT-009) - Art, music, video, brand"
    "📈-bizdev" = "📈 BizDev (AGT-008) - Business, finance, tax"
    "🔒-guardian" = "🔒 Guardian (AGT-003) - Security, quality (Future)"
    
    "📋-tasks" = "📋 Task management and tracking."
    "🔗-handoffs" = "🔗 Cross-agent handoffs and context transfers."
    "📊-cross-chat" = "📊 Real-time status of all agent chats."
    "💬-pm-office" = "💬 PM-Agent coordination office."
    
    "📢-alerts" = "🚨 CI/CD alerts, monitoring notifications."
    "🔔-notifications" = "🔔 GitHub commits, PR updates, deployments."
    "🎙️-voice" = "🎙️ Voice channel for team discussions."
    
    "showcase" = "🌟 Showcase your work, share achievements!"
    "feedback" = "💭 Give and receive feedback."
    "off-topic" = "☕ Chat about anything!"
}

foreach ($ch in $allChannels) {
    if ($topics[$ch.name]) {
        $topicUrl = "https://discord.com/api/v10/channels/$($ch.id)"
        $body = @{ topic = $topics[$ch.name] } | ConvertTo-Json -Compress
        
        try {
            Invoke-RestMethod -Uri $topicUrl -Method PATCH -Headers $headers -Body $body | Out-Null
            Write-Host "  [✓] Topic set: #$($ch.name)" -ForegroundColor Green
        } catch {
            Write-Host "  [✗] Failed: #$($ch.name)" -ForegroundColor Red
        }
    }
}

# ============================================
# STEP 4: POST WELCOME MESSAGE
# ============================================

Write-Host ""
Write-Host "════════════════════════════════════════════════════════════" -ForegroundColor Cyan
Write-Host "     POSTING WELCOME MESSAGE..." -ForegroundColor Cyan
Write-Host "════════════════════════════════════════════════════════════" -ForegroundColor Cyan

$welcomeChannel = ($allChannels | Where-Object { $_.name -eq "welcome" }).id

if ($welcomeChannel) {
    $welcomeMsg = @"
# 👋 Welcome to KLM V2 AI Agent Hub!

## Your Multi-Agent AI Development Ecosystem

This server coordinates **6+ AI agents** building the Khmer Lyric Mastery platform.

---

## 🤖 Available Agents

| Agent | Role | Channel |
|-------|------|---------|
| @OpenCode | Backend, API, Infra | #💻-opencode |
| @Molt | Content, Processing | #🎵-molt |
| @Creative | Art, Music, Brand | #🎨-creative |
| @BizDev | Business, Finance | #📈-bizdev |
| @Historian | Documentation | #📚-historian |

---

## 📁 Quick Links

- 📖 [Documentation](../channels/📚-historian)
- 📊 [Cross-Chat Status](../channels/📊-cross-chat)
- 📋 [Tasks](../channels/📋-tasks)
- 🔗 [Handoffs](../channels/🔗-handoffs)

---

## 🎮 Getting Started

1. **Read #rules** - Guidelines for the server
2. **Check #cross-chat** - See what agents are doing
3. **Pick a channel** - Based on your task
4. **Use !commands** - Interact with the bot

---

*🤖 Auto-generated by KLM V2 Setup Script*
"@
    
    $msgUrl = "https://discord.com/api/v10/channels/$welcomeChannel/messages"
    $body = @{ content = $welcomeMsg } | ConvertTo-Json -Compress
    
    try {
        Invoke-RestMethod -Uri $msgUrl -Method Post -Headers $headers -Body $body | Out-Null
        Write-Host "[✓] Welcome message posted" -ForegroundColor Green
    } catch {
        Write-Host "[✗] Failed to post welcome message" -ForegroundColor Red
    }
} else {
    Write-Host "[!] Welcome channel not found" -ForegroundColor Yellow
}

# ============================================
# STEP 5: VERIFY BOT
# ============================================

Write-Host ""
Write-Host "════════════════════════════════════════════════════════════" -ForegroundColor Cyan
Write-Host "     VERIFICATION" -ForegroundColor Cyan
Write-Host "════════════════════════════════════════════════════════════" -ForegroundColor Cyan

try {
    $botInfo = Invoke-RestMethod -Uri "https://discord.com/api/v10/users/@me" -Method Get -Headers $headers
    Write-Host "[✓] Bot connected: $($botInfo.username)" -ForegroundColor Green
} catch {
    Write-Host "[✗] Bot connection failed" -ForegroundColor Red
}

try {
    $guildInfo = Invoke-RestMethod -Uri "https://discord.com/api/v10/guilds/$guildId" -Method Get -Headers $headers
    Write-Host "[✓] Server: $($guildInfo.name)" -ForegroundColor Green
    Write-Host "[✓] Channels: $($allChannels.Count)" -ForegroundColor Green
} catch {
    Write-Host "[✗] Server access failed" -ForegroundColor Red
}

Write-Host ""
Write-Host "════════════════════════════════════════════════════════════" -ForegroundColor Cyan
Write-Host "     SETUP COMPLETE!" -ForegroundColor Cyan
Write-Host "════════════════════════════════════════════════════════════" -ForegroundColor Cyan
Write-Host ""
Write-Host "[✓] Roles created: 10" -ForegroundColor Green
Write-Host "[✓] Topics set: $($topics.Count) channels" -ForegroundColor Green
Write-Host "[✓] Welcome message posted" -ForegroundColor Green
Write-Host ""
Write-Host "NEXT STEPS:" -ForegroundColor White
Write-Host "1. Assign roles to users in Server Settings → Members" -ForegroundColor Gray
Write-Host "2. Add bot token to .env file" -ForegroundColor Gray
Write-Host "3. Run: python -m discord_bot.bot" -ForegroundColor Gray
Write-Host ""
Write-Host "BOT COMMANDS:" -ForegroundColor White
Write-Host "  !status          → Agent dashboard" -ForegroundColor Gray
Write-Host "  !handoff [from] [to] → Cross-agent handoff" -ForegroundColor Gray
Write-Host "  !task add [desc] → Add task" -ForegroundColor Gray
Write-Host "  !hub journal [agent] → Log journal" -ForegroundColor Gray
Write-Host ""
