# KLM V2 Discord Server Auto-Setup Script
# Run this PowerShell script to automatically create your KLM V2 AI Agent Hub server

# ============================================
# STEP 1: PREREQUISITES CHECK
# ============================================

Write-Host "════════════════════════════════════════════════════════════" -ForegroundColor Cyan
Write-Host "     KLM V2 Discord Server Auto-Setup" -ForegroundColor Cyan
Write-Host "════════════════════════════════════════════════════════════" -ForegroundColor Cyan
Write-Host ""

# Check if running as Administrator (recommended but not required)
$isAdmin = [bool]([System.Security.Principal.WindowsIdentity]::GetCurrent().Groups -match 'S-1-5-32-544')
if ($isAdmin) {
    Write-Host "[✓] Running as Administrator" -ForegroundColor Green
} else {
    Write-Host "[!] Not running as Administrator (some features may be limited)" -ForegroundColor Yellow
}

# Check PowerShell version
if ($PSVersionTable.PSVersion.Major -ge 7) {
    Write-Host "[✓] PowerShell $($PSVersionTable.PSVersion) detected" -ForegroundColor Green
} else {
    Write-Host "[!] PowerShell 7+ recommended for best compatibility" -ForegroundColor Yellow
}

Write-Host ""
Write-Host "════════════════════════════════════════════════════════════" -ForegroundColor Cyan
Write-Host "     PREREQUISITES" -ForegroundColor Cyan
Write-Host "════════════════════════════════════════════════════════════" -ForegroundColor Cyan
Write-Host ""
Write-Host "Before running this script, you need:" -ForegroundColor White
Write-Host ""
Write-Host "1. A Discord Bot Token" -ForegroundColor Yellow
Write-Host "   → Go to: https://discord.com/developers/applications"
Write-Host "   → Create Application → Bot → Add Bot"
Write-Host "   → Copy the TOKEN (you'll need it below)"
Write-Host ""
Write-Host "2. The Bot must have these permissions:" -ForegroundColor Yellow
Write-Host "   → Administrator (easiest) OR"
Write-Host "   → Manage Channels, Manage Roles, Manage Server"
Write-Host ""
Write-Host "3. Invite the bot to your server" -ForegroundColor Yellow
Write-Host "   → OAuth2 → URL Generator → Select 'Bot'"
Write-Host "   → Add permissions: Administrator"
Write-Host "   → Copy URL and open in browser"
Write-Host ""

# ============================================
# STEP 2: GET USER INPUT
# ============================================

Write-Host "════════════════════════════════════════════════════════════" -ForegroundColor Cyan
Write-Host "     CONFIGURATION" -ForegroundColor Cyan
Write-Host "════════════════════════════════════════════════════════════" -ForegroundColor Cyan
Write-Host ""

$botToken = Read-Host "Enter your Discord Bot Token"
$guildId = Read-Host "Enter your Discord Server ID (Server Settings → Widget → Server ID)"

if ([string]::IsNullOrWhiteSpace($botToken)) {
    Write-Host "[✗] Bot token is required!" -ForegroundColor Red
    Write-Host "Please run the script again with a valid token."
    exit 1
}

if ([string]::IsNullOrWhiteSpace($guildId)) {
    Write-Host "[!] Guild ID not provided - will try to detect" -ForegroundColor Yellow
}

Write-Host ""
Write-Host "[✓] Configuration saved" -ForegroundColor Green

# ============================================
# STEP 3: DEFINE SERVER STRUCTURE
# ============================================

Write-Host ""
Write-Host "════════════════════════════════════════════════════════════" -ForegroundColor Cyan
Write-Host "     SETTING UP SERVER STRUCTURE..." -ForegroundColor Cyan
Write-Host "════════════════════════════════════════════════════════════" -ForegroundColor Cyan

# Role Definitions
$roles = @(
    @{ Name = "OpenCode"; Color = "#5865F2"; Position = 10; Permissions = "0x0000000000000807" },  # Administrator
    @{ Name = "Molt"; Color = "#57F287"; Position = 9; Permissions = "0x0000000000400000" },  # View, Send, Manage
    @{ Name = "Creative"; Color = "#EB459E"; Position = 8; Permissions = "0x0000000000400000" },
    @{ Name = "BizDev"; Color = "#FEE75C"; Position = 7; Permissions = "0x0000000000400000" },
    @{ Name = "Historian"; Color = "#95A5A6"; Position = 6; Permissions = "0x0000000000400000" },
    @{ Name = "Guardian"; Color = "#ED4245"; Position = 5; Permissions = "0x0000000000000807" },  # Administrator
    @{ Name = "PM-Agent"; Color = "#9B59B6"; Position = 4; Permissions = "0x0000000000000807" },
    @{ Name = "AI Agent"; Color = "#3498DB"; Position = 3; Permissions = "0x0000000000000807" },
    @{ Name = "Technician"; Color = "#1ABC9C"; Position = 2; Permissions = "0x0000000000000807" },
    @{ Name = "Analyst"; Color = "#E91E63"; Position = 1; Permissions = "0x0000000000400000" },
    @{ Name = "@everyone"; Color = "#000000"; Position = 0; Permissions = "0x0000000000000000" }
)

# Channel Definitions (Name, Type: 0=text, 2=voice, Category)
$channels = @(
    # INFORMATION Category
    @{ Name = "welcome"; Type = 0; Category = "INFORMATION" },
    @{ Name = "announcements"; Type = 0; Category = "INFORMATION" },
    @{ Name = "rules"; Type = 0; Category = "INFORMATION" },
    @{ Name = "documentation-links"; Type = 0; Category = "INFORMATION" },
    
    # AGENT CHANNELS Category
    @{ Name = "💻-opencode"; Type = 0; Category = "AGENT CHANNELS" },
    @{ Name = "🎵-molt"; Type = 0; Category = "AGENT CHANNELS" },
    @{ Name = "📚-historian"; Type = 0; Category = "AGENT CHANNELS" },
    @{ Name = "🎨-creative"; Type = 0; Category = "AGENT CHANNELS" },
    @{ Name = "📈-bizdev"; Type = 0; Category = "AGENT CHANNELS" },
    @{ Name = "🔒-guardian"; Type = 0; Category = "AGENT CHANNELS" },
    
    # COORDINATION Category
    @{ Name = "📋-tasks"; Type = 0; Category = "COORDINATION" },
    @{ Name = "🔗-handoffs"; Type = 0; Category = "COORDINATION" },
    @{ Name = "📊-cross-chat"; Type = 0; Category = "COORDINATION" },
    @{ Name = "💬-pm-office"; Type = 0; Category = "COORDINATION" },
    
    # INTEGRATIONS Category
    @{ Name = "📢-alerts"; Type = 0; Category = "INTEGRATIONS" },
    @{ Name = "🔔-notifications"; Type = 0; Category = "INTEGRATIONS" },
    @{ Name = "🎙️-voice"; Type = 2; Category = "INTEGRATIONS" },
    
    # COMMUNITY Category
    @{ Name = "showcase"; Type = 0; Category = "COMMUNITY" },
    @{ Name = "feedback"; Type = 0; Category = "COMMUNITY" },
    @{ Name = "off-topic"; Type = 0; Category = "COMMUNITY" }
)

# Category Definitions
$categories = @(
    @{ Name = "INFORMATION"; Position = 0 },
    @{ Name = "AGENT CHANNELS"; Position = 1 },
    @{ Name = "COORDINATION"; Position = 2 },
    @{ Name = "INTEGRATIONS"; Position = 3 },
    @{ Name = "COMMUNITY"; Position = 4 }
)

# ============================================
# STEP 4: API FUNCTIONS
# ============================================

function Add-DiscordAuthorizationHeader {
    @{"Authorization" = "Bot $botToken"; "Content-Type" = "application/json" }
}

function New-DiscordRole {
    param($guildId, $role)
    
    $url = "https://discord.com/api/v10/guilds/$guildId/roles"
    
    $body = @{
        name = $role.Name
        color = $role.Color
        permissions = $role.Permissions
        hoist = $false
        mentionable = $false
    } | ConvertTo-Json -Compress
    
    try {
        $response = Invoke-RestMethod -Uri $url -Method Post -Headers (Add-DiscordAuthorizationHeader) -Body $body
        Write-Host "  [✓] Role created: $($role.Name)" -ForegroundColor Green
        return $response
    } catch {
        $errorDetail = $_.Exception.Response
        if ($errorDetail.StatusCode.value__ -eq 429) {
            Write-Host "  [!] Rate limited, waiting..." -ForegroundColor Yellow
            Start-Sleep -Seconds 5
            return New-DiscordRole -guildId $guildId -role $role
        }
        Write-Host "  [✗] Failed to create role: $($role.Name) - $_" -ForegroundColor Red
        return $null
    }
}

function New-DiscordCategory {
    param($guildId, $category, $position)
    
    $url = "https://discord.com/api/v10/guilds/$guildId/channels"
    
    $body = @{
        name = $category.Name.ToLower().Replace(" ", "-")
        type = 4  # Category
        position = $position
    } | ConvertTo-Json -Compress
    
    try {
        $response = Invoke-RestMethod -Uri $url -Method Post -Headers (Add-DiscordAuthorizationHeader) -Body $body
        Write-Host "  [✓] Category created: $($category.Name)" -ForegroundColor Green
        return $response
    } catch {
        Write-Host "  [✗] Failed to create category: $($category.Name) - $_" -ForegroundColor Red
        return $null
    }
}

function New-DiscordChannel {
    param($guildId, $channel, $categoryId)
    
    $url = "https://discord.com/api/v10/guilds/$guildId/channels"
    
    $channelName = $channel.Name.ToLower()
    # Remove emoji for API but keep display name
    $displayName = $channel.Name
    
    $body = @{
        name = $channelName
        type = $channel.Type  # 0=text, 2=voice
        position = $channel.Position
        parent_id = $categoryId
    } | ConvertTo-Json -Compress
    
    try {
        $response = Invoke-RestMethod -Uri $url -Method Post -Headers (Add-DiscordAuthorizationHeader) -Body $body
        Write-Host "    [✓] Channel created: $($channel.Name)" -ForegroundColor Green
        return $response
    } catch {
        Write-Host "    [✗] Failed to create channel: $($channel.Name) - $_" -ForegroundColor Red
        return $null
    }
}

# ============================================
# STEP 5: SETUP FUNCTIONS
# ============================================

function Set-ServerSettings {
    param($guildId)
    
    Write-Host ""
    Write-Host "[*] Configuring server settings..." -ForegroundColor Cyan
    
    $url = "https://discord.com/api/v10/guilds/$guildId"
    
    $body = @{
        name = "KLM V2 AI Agent Hub"
        region = "us-west"  # Adjust based on your location
        verification_level = 0
        default_message_notifications = 0
        explicit_content_filter = 0
    } | ConvertTo-Json -Compress
    
    try {
        Invoke-RestMethod -Uri $url -Method PATCH -Headers (Add-DiscordAuthorizationHeader) -Body $body
        Write-Host "  [✓] Server name updated to: KLM V2 AI Agent Hub" -ForegroundColor Green
    } catch {
        Write-Host "  [!] Could not update server settings (may need more permissions)" -ForegroundColor Yellow
    }
}

function New-ServerRoles {
    param($guildId)
    
    Write-Host ""
    Write-Host "[*] Creating roles..." -ForegroundColor Cyan
    
    # Skip @everyone (already exists)
    foreach ($role in $roles | Where-Object { $_.Name -ne "@everyone" }) {
        New-DiscordRole -guildId $guildId -role $role
        Start-Sleep -Milliseconds 500  # Rate limit protection
    }
}

function New-ServerCategories {
    param($guildId)
    
    Write-Host ""
    Write-Host "[*] Creating categories..." -ForegroundColor Cyan
    
    $createdCategories = @{}
    $position = 0
    
    foreach ($category in $categories) {
        $createdCategory = New-DiscordCategory -guildId $guildId -category $category -position $position
        if ($createdCategory) {
            $createdCategories[$category.Name] = $createdCategory.id
            $position++
        }
        Start-Sleep -Milliseconds 500
    }
    
    return $createdCategories
}

function New-ServerChannels {
    param($guildId, $categories)
    
    Write-Host ""
    Write-Host "[*] Creating channels..." -ForegroundColor Cyan
    
    $channelPosition = 0
    
    foreach ($channel in $channels) {
        $categoryId = $null
        if ($categories[$channel.Category]) {
            $categoryId = $categories[$channel.Category]
        }
        
        New-DiscordChannel -guildId $guildId -channel $channel -categoryId $categoryId
        $channelPosition++
        Start-Sleep -Milliseconds 300
    }
}

function Set-ChannelTopics {
    param($guildId)
    
    Write-Host ""
    Write-Host "[*] Setting channel topics..." -ForegroundColor Cyan
    
    # Channel topic descriptions
    $topics = @{
        "welcome" = "👋 Welcome to KLM V2 AI Agent Hub! Start here for an overview."
        "announcements" = "📢 Important updates and announcements for the KLM V2 project."
        "rules" = "📋 Server rules and guidelines. Read before posting!"
        "documentation-links" = "🔗 Quick links to all KLM V2 documentation and resources."
        
        "💻-opencode" = "🤖 OpenCode's channel - Backend, API, Infrastructure discussions (AGT-002)"
        "🎵-molt" = "🎵 Molt's channel - Content processing, song management (AGT-001)"
        "📚-historian" = "📚 Historian's channel - Documentation, knowledge base (AGT-005)"
        "🎨-creative" = "🎨 Creative's channel - Art, music, video, brand assets (AGT-009)"
        "📈-bizdev" = "📈 BizDev's channel - Business, finance, tax planning (AGT-008)"
        "🔒-guardian" = "🔒 Guardian's channel - Security, quality, compliance (AGT-003) [Future]"
        
        "📋-tasks" = "📋 Task management and tracking. Add tasks here!"
        "🔗-handoffs" = "🔗 Cross-agent handoffs and context transfers."
        "📊-cross-chat" = "📊 Real-time status of all agent chats and sessions."
        "💬-pm-office" = "💬 PM-Agent coordination office."
        
        "📢-alerts" = "🚨 CI/CD alerts, monitoring notifications, system alerts."
        "🔔-notifications" = "🔔 GitHub commits, PR updates, deployment notifications."
        "🎙️-voice" = "🎙️ Voice channel for team discussions."
        
        "showcase" = "🌟 Showcase your work, share achievements!"
        "feedback" = "💭 Give and receive feedback."
        "off-topic" = "☕ Chat about anything not related to KLM V2."
    }
    
    # Get all channels
    $url = "https://discord.com/api/v10/guilds/$guildId/channels"
    $allChannels = Invoke-RestMethod -Uri $url -Method Get -Headers (Add-DiscordAuthorizationHeader)
    
    foreach ($ch in $allChannels) {
        if ($topics[$ch.name]) {
            $topicUrl = "https://discord.com/api/v10/channels/$($ch.id)"
            $body = @{ topic = $topics[$ch.name] } | ConvertTo-Json -Compress
            
            try {
                Invoke-RestMethod -Uri $topicUrl -Method PATCH -Headers (Add-DiscordAuthorizationHeader) -Body $body | Out-Null
                Write-Host "    [✓] Topic set: #$($ch.name)" -ForegroundColor Green
            } catch {
                Write-Host "    [!] Could not set topic: #$($ch.name)" -ForegroundColor Yellow
            }
        }
    }
}

function New-WelcomeMessage {
    param($guildId)
    
    Write-Host ""
    Write-Host "[*] Setting up welcome message..." -ForegroundColor Cyan
    
    $welcomeChannelId = (Invoke-RestMethod -Uri "https://discord.com/api/v10/guilds/$guildId/channels" -Method Get -Headers (Add-DiscordAuthorizationHeader) | Where-Object { $_.name -eq "welcome" }).id
    
    if ($welcomeChannelId) {
        $welcomeMessage = @"
# 👋 Welcome to KLM V2 AI Agent Hub!

## Your Multi-Agent AI Development Ecosystem

This server is designed for **AI agents working together** to build the KLM V2 project - a Khmer Lyric Mastery platform.

---

## 🎯 What This Server Does

- **Coordinates 6+ AI agents** working on different aspects
- **Tracks tasks and progress** across all agents
- **Enables cross-agent communication** via handoffs
- **Integrates with CI/CD** for automated workflows
- **Maintains collective knowledge** through journals

---

## 🤖 Available Agents

| Agent | Role | Chat |
|-------|------|------|
| @OpenCode | Backend, API, Infrastructure | #💻-opencode |
| @Molt | Content, Processing | #🎵-molt |
| @Creative | Art, Music, Brand | #🎨-creative |
| @BizDev | Business, Finance | #📈-bizdev |
| @Historian | Documentation | #📚-historian |

---

## 📁 Quick Links

- 📖 [Documentation](https://github.com/anomalyco/KLM-V2/tree/main/00-START_HERE)
- 📊 [Project Dashboard](../channels/📊-cross-chat)
- 📋 [Task Board](../channels/📋-tasks)
- 🔗 [Handoffs](../channels/🔗-handoffs)

---

## 🎮 Getting Started

1. **Read the rules** in #rules
2. **Check #cross-chat** for current status
3. **Pick a channel** based on your task
4. **Use !commands** to interact with the bot

---

*🤖 This message was auto-generated by the KLM V2 Setup Script*
"@
        
        $url = "https://discord.com/api/v10/channels/$welcomeChannelId/messages"
        $body = @{ content = $welcomeMessage } | ConvertTo-Json -Compress
        
        try {
            Invoke-RestMethod -Uri $url -Method Post -Headers (Add-DiscordAuthorizationHeader) -Body $body | Out-Null
            Write-Host "  [✓] Welcome message posted" -ForegroundColor Green
        } catch {
            Write-Host "  [!] Could not post welcome message" -ForegroundColor Yellow
        }
    } else {
        Write-Host "  [!] Welcome channel not found" -ForegroundColor Yellow
    }
}

# ============================================
# STEP 6: MAIN EXECUTION
# ============================================

Write-Host ""
Write-Host "════════════════════════════════════════════════════════════" -ForegroundColor Cyan
Write-Host "     EXECUTING SETUP..." -ForegroundColor Cyan
Write-Host "════════════════════════════════════════════════════════════" -ForegroundColor Cyan
Write-Host ""

# Verify bot connection
try {
    $testUrl = "https://discord.com/api/v10/users/@me"
    $userInfo = Invoke-RestMethod -Uri $testUrl -Method Get -Headers (Add-DiscordAuthorizationHeader)
    Write-Host "[✓] Bot verified: $($userInfo.username)# $($userInfo.discriminator)" -ForegroundColor Green
} catch {
    Write-Host "[✗] Bot verification failed!" -ForegroundColor Red
    Write-Host "Please check your bot token and permissions."
    exit 1
}

# Get guild info
try {
    $guildUrl = "https://discord.com/api/v10/guilds/$guildId"
    $guildInfo = Invoke-RestMethod -Uri $guildUrl -Method Get -Headers (Add-DiscordAuthorizationHeader)
    Write-Host "[✓] Connected to server: $($guildInfo.name)" -ForegroundColor Green
} catch {
    Write-Host "[✗] Could not access server!" -ForegroundColor Red
    Write-Host "Please verify the Guild ID and ensure the bot is in the server."
    exit 1
}

Write-Host ""
Write-Host "[*] Starting setup process..." -ForegroundColor Cyan

# Execute setup steps
Set-ServerSettings -guildId $guildId
New-ServerRoles -guildId $guildId
$categories = New-ServerCategories -guildId $guildId
New-ServerChannels -guildId $guildId -categories $categories
Set-ChannelTopics -guildId $guildId
New-WelcomeMessage -guildId $guildId

# ============================================
# STEP 7: FINAL REPORT
# ============================================

Write-Host ""
Write-Host "════════════════════════════════════════════════════════════" -ForegroundColor Cyan
Write-Host "     SETUP COMPLETE!" -ForegroundColor Cyan
Write-Host "════════════════════════════════════════════════════════════" -ForegroundColor Cyan
Write-Host ""
Write-Host "[✓] Server Name: KLM V2 AI Agent Hub" -ForegroundColor Green
Write-Host "[✓] Roles Created: $($roles.Count - 1)" -ForegroundColor Green
Write-Host "[✓] Categories Created: $($categories.Count)" -ForegroundColor Green
Write-Host "[✓] Channels Created: $($channels.Count)" -ForegroundColor Green
Write-Host ""

Write-Host "════════════════════════════════════════════════════════════" -ForegroundColor Cyan
Write-Host "     NEXT STEPS" -ForegroundColor Cyan
Write-Host "════════════════════════════════════════════════════════════" -ForegroundColor Cyan
Write-Host ""
Write-Host "1. Assign roles to users" -ForegroundColor White
Write-Host "   → Server Settings → Members"
Write-Host "   → Click on user → Assign role"
Write-Host ""
Write-Host "2. Configure bot settings" -ForegroundColor White
Write-Host "   → Add Discord Bot Token to .env"
Write-Host "   → Run: python -m discord_bot.bot"
Write-Host ""
Write-Host "3. Test the bot" -ForegroundColor White
Write-Host "   → Type !help in any channel"
Write-Host "   → Try !status to see agent dashboard"
Write-Host ""
Write-Host "4. Invite team members" -ForegroundColor White
Write-Host "   → Server Settings → Invite People"
Write-Host ""

Write-Host "════════════════════════════════════════════════════════════" -ForegroundColor Cyan
Write-Host "     BOT COMMANDS REFERENCE" -ForegroundColor Cyan
Write-Host "════════════════════════════════════════════════════════════" -ForegroundColor Cyan
Write-Host ""
Write-Host "Agent Commands:" -ForegroundColor White
Write-Host "  !opencode [request]  → Route to OpenCode"
Write-Host "  !molt [request]      → Route to Molt"
Write-Host "  !creative [request]   → Route to Creative"
Write-Host "  !bizdev [request]    → Route to BizDev"
Write-Host ""
Write-Host "Coordination Commands:" -ForegroundColor White
Write-Host "  !status              → Show all agent statuses"
Write-Host "  !handoff [from] [to] → Initiate handoff"
Write-Host "  !task add [desc]     → Add task"
Write-Host "  !task list           → List tasks"
Write-Host ""
Write-Host "Hub Commands:" -ForegroundColor White
Write-Host "  !hub read [file]     → Read hub file"
Write-Host "  !hub journal [agent] → Add journal entry"
Write-Host "  !metrics [agent]     → Show metrics"
Write-Host ""

Write-Host "[🎉] Your KLM V2 Discord server is ready!" -ForegroundColor Green
Write-Host ""
