# KLM V2 Discord Bot - Quick Run Script
# Run this to quickly set up your Discord server

Write-Host "════════════════════════════════════════════════════════════" -ForegroundColor Cyan
Write-Host "     KLM V2 Discord - Quick Setup" -ForegroundColor Cyan
Write-Host "════════════════════════════════════════════════════════════" -ForegroundColor Cyan
Write-Host ""

# Get Discord Bot Token
$botToken = Read-Host "Enter your Discord Bot Token"
$guildId = Read-Host "Enter your Discord Server ID (right-click server name → Copy ID)"

if ([string]::IsNullOrWhiteSpace($botToken)) {
    Write-Host "[✗] Bot token is required!" -ForegroundColor Red
    exit 1
}

$headers = @{"Authorization" = "Bot $botToken"; "Content-Type" = "application/json"}

Write-Host ""
Write-Host "[*] Connecting to Discord..." -ForegroundColor Cyan

# Verify bot
try {
    $botInfo = Invoke-RestMethod -Uri "https://discord.com/api/v10/users/@me" -Method Get -Headers $headers
    Write-Host "[✓] Bot: $($botInfo.username)" -ForegroundColor Green
} catch {
    Write-Host "[✗] Invalid bot token!" -ForegroundColor Red
    exit 1
}

# Verify server
try {
    $guildInfo = Invoke-RestMethod -Uri "https://discord.com/api/v10/guilds/$guildId" -Method Get -Headers $headers
    Write-Host "[✓] Server: $($guildInfo.name)" -ForegroundColor Green
} catch {
    Write-Host "[✗] Invalid Server ID! Right-click server name → Copy ID" -ForegroundColor Red
    exit 1
}

Write-Host ""
Write-Host "[*] Creating roles..." -ForegroundColor Cyan

# Create roles
$roles = @(
    @{Name="OpenCode"; Color="5865F2"},
    @{Name="Molt"; Color="57F287"},
    @{Name="Creative"; Color="EB459E"},
    @{Name="BizDev"; Color="FEE75C"},
    @{Name="Historian"; Color="95A5A6"},
    @{Name="Guardian"; Color="ED4245"},
    @{Name="PM-Agent"; Color="9B59B6"},
    @{Name="AI Agent"; Color="3498DB"},
    @{Name="Technician"; Color="1ABC9C"},
    @{Name="Analyst"; Color="E91E63"}
)

foreach ($role in $roles) {
    $url = "https://discord.com/api/v10/guilds/$guildId/roles"
    $body = @{name=$role.Name; color=$role.Color; permissions="0x0000000000400000"} | ConvertTo-Json -Compress
    Invoke-RestMethod -Uri $url -Method Post -Headers $headers -Body $body | Out-Null
    Write-Host "  [✓] @ $($role.Name)" -ForegroundColor Green
    Start-Sleep -Milliseconds 300
}

Write-Host ""
Write-Host "[*] Setting channel topics..." -ForegroundColor Cyan

# Get channels and set topics
$allChannels = Invoke-RestMethod -Uri "https://discord.com/api/v10/guilds/$guildId/channels" -Method Get -Headers $headers

$topics = @{
    "welcome" = "👋 Welcome to KLM V2 AI Agent Hub!"
    "announcements" = "📢 Important updates"
    "rules" = "📋 Server guidelines"
    "documentation-links" = "📚 Documentation links"
    "💻-opencode" = "🤖 OpenCode (AGT-002) - Backend & API"
    "🎵-molt" = "🎵 Molt (AGT-001) - Content & Processing"
    "📚-historian" = "📚 Historian (AGT-005) - Documentation"
    "🎨-creative" = "🎨 Creative (AGT-009) - Art & Music"
    "📈-bizdev" = "📈 BizDev (AGT-008) - Business & Finance"
    "🔒-guardian" = "🔒 Guardian (AGT-003) - Security"
    "📋-tasks" = "📋 Task management"
    "🔗-handoffs" = "🔗 Cross-agent handoffs"
    "📊-cross-chat" = "📊 Multi-agent status"
    "💬-pm-office" = "💬 PM-Agent coordination"
    "📢-alerts" = "🚨 CI/CD alerts"
    "🔔-notifications" = "🔔 GitHub notifications"
    "showcase" = "🌟 Work showcase"
    "feedback" = "💭 Feedback"
    "off-topic" = "☕ General chat"
}

foreach ($ch in $allChannels) {
    if ($topics[$ch.name]) {
        $topicUrl = "https://discord.com/api/v10/channels/$($ch.id)"
        $body = @{topic=$topics[$ch.name]} | ConvertTo-Json -Compress
        Invoke-RestMethod -Uri $topicUrl -Method PATCH -Headers $headers -Body $body | Out-Null
        Write-Host "  [✓] #$($ch.name)" -ForegroundColor Green
    }
}

Write-Host ""
Write-Host "[*] Posting welcome message..." -ForegroundColor Cyan

# Post welcome message
$welcomeCh = ($allChannels | Where-Object {$_.name -eq "welcome"}).id
if ($welcomeCh) {
    $msg = @"
# 👋 Welcome to KLM V2 AI Agent Hub!

## Multi-Agent AI Development Ecosystem

6+ AI agents building the Khmer Lyric Mastery platform.

## 🤖 Agents

- @OpenCode → #💻-opencode
- @Molt → #🎵-molt
- @Creative → #🎨-creative
- @BizDev → #📈-bizdev
- @Historian → #📚-historian

## 📁 Quick Links

- 📊 Cross-Chat: #📊-cross-chat
- 📋 Tasks: #📋-tasks
- 🔗 Handoffs: #🔗-handoffs

## 🎮 Commands

- `!status` → Agent dashboard
- `!handoff [from] [to]` → Handoff
- `!task add [desc]` → Add task
- `!hub journal [agent]` → Log journal

*🤖 Auto-generated*
"@
    $msgUrl = "https://discord.com/api/v10/channels/$welcomeCh/messages"
    $body = @{content=$msg} | ConvertTo-Json -Compress
    Invoke-RestMethod -Uri $msgUrl -Method Post -Headers $headers -Body $body | Out-Null
    Write-Host "  [✓] Welcome message posted" -ForegroundColor Green
}

Write-Host ""
Write-Host "════════════════════════════════════════════════════════════" -ForegroundColor Green
Write-Host "     🎉 SETUP COMPLETE!" -ForegroundColor Green
Write-Host "════════════════════════════════════════════════════════════" -ForegroundColor Green
Write-Host ""
Write-Host "NEXT STEPS:" -ForegroundColor White
Write-Host "1. Add bot token to .env file" -ForegroundColor Gray
Write-Host "2. Install deps: pip install -r requirements.txt" -ForegroundColor Gray
Write-Host "3. Run bot: python -m discord_bot.bot" -ForegroundColor Gray
Write-Host ""
Write-Host "COMMANDS:" -ForegroundColor White
Write-Host "  !status       → Agent dashboard" -ForegroundColor Gray
Write-Host "  !handoff      → Cross-agent handoff" -ForegroundColor Gray
Write-Host "  !task         → Task management" -ForegroundColor Gray
Write-Host "  !hub          → Hub integration" -ForegroundColor Gray
Write-Host ""
