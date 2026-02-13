# OpenCode Remote Access from Android

> **Guide for accessing OpenCode from your Android device via web browser**
> **Created:** 2026-02-11
> **Status:** Ready to Use

---

## 🎯 Overview

This guide explains how to run OpenCode on your PC and access it from an Android browser. You'll get full chat functionality, prompt sending, and session management.

---

## 📋 Prerequisites

### On Your PC (Server)
- OpenCode installed (`npm install -g opencode-ai`)
- Node.js 18+ installed
- PC must be on 24/7 or running when you need access

### On Your Android
- Any modern browser (Chrome, Firefox, Samsung Internet)
- Optional: Termux (for SSH tunneling when away from home)

---

## 🏠 Option A: Local Network Access (Same WiFi)

### Step 1: Start OpenCode Web Server

Open a terminal on your PC:

```bash
# Basic start (no password)
opencode web --port 4096 --hostname 0.0.0.0

# WITH password protection (recommended)
OPENCODE_SERVER_PASSWORD=your-secret-password opencode web --port 4096 --hostname 0.0.0.0

# Custom port (if 4096 is busy)
opencode web --port 8080 --hostname 0.0.0.0
```

### Step 2: Find Your PC's IP Address

**Windows:**
```cmd
ipconfig
```
Look for IPv4 Address under your network adapter (e.g., `192.168.1.100`)

**macOS/Linux:**
```bash
ifconfig | grep "inet " | grep -v 127.0.0.1
# or
ip addr show | grep "inet " | grep -v 127.0.0.1
```

### Step 3: Access from Android

1. Open browser on Android
2. Navigate to: `http://[YOUR-PC-IP]:4096`
   - Example: `http://192.168.1.100:4096`
3. If password protected, enter:
   - Username: `opencode`
   - Password: `your-secret-password`

### Step 4: Start Chatting!

Once connected, you can:
- Type prompts in the chat box
- Use `/help` to see available commands
- Send natural language requests
- View file changes in real-time

---

## 🌐 Option B: Remote Access (Internet - SSH Tunneling)

When you're **away from home WiFi**, use SSH tunneling for secure access.

### Step 1: Set Up SSH Server on Your PC

**Windows (PowerShell as Administrator):**
```powershell
# Install OpenSSH Server
Add-WindowsCapability -Online -Name OpenSSH.Server~~~~0.0.1.0
Start-Service sshd
Set-Service -Name sshd -StartupType Automatic
```

**macOS/Linux:**
```bash
# Usually pre-installed, or:
sudo systemctl enable ssh
sudo systemctl start ssh
```

### Step 2: Configure SSH (Optional but Recommended)

Edit `/etc/ssh/sshd_config` (Linux/Mac):
```
Port 2222
PermitRootLogin no
PasswordAuthentication yes
```

Restart SSH: `sudo systemctl restart sshd`

### Step 3: Set Up Port Forwarding on Router

1. Access your router admin page (usually `192.168.1.1`)
2. Find "Port Forwarding" or "Virtual Servers"
3. Add rule:
   - External Port: `2222`
   - Internal Port: `22`
   - Internal IP: Your PC's IP
   - Protocol: TCP
4. Save and apply

### Step 4: SSH Tunnel from Android

**Option A: Using Termux on Android**

```bash
# Install Termux from F-Droid
pkg update && pkg install openssh -y

# Connect to your home PC
ssh -L 4096:localhost:4096 your-username@your-public-ip -p 2222
```

**Option B: Using JuiceSSH (Android App)**

1. Install JuiceSSH from Play Store
2. Create connection:
   - Host: Your public IP
   - Port: 2222
   - Username: Your PC username
3. Create port forward:
   - Type: Local
   - Source port: 4096
   - Destination: localhost:4096
4. Connect

### Step 5: Access OpenCode

After SSH tunnel is active:
1. Open browser on Android
2. Go to: `http://localhost:4096`
3. Log in with your OpenCode password

---

## 🔧 Troubleshooting

### "Connection Refused" Error

1. **Check if OpenCode is running:**
   ```bash
   # On PC
   netstat -an | grep 4096
   # or
   lsof -i :4096
   ```

2. **Verify firewall allows port:**
   - Windows: `netsh advfirewall firewall add rule name="OpenCode" dir=in action=allow protocol=TCP localport=4096`
   - Linux: `sudo ufw allow 4096/tcp`

3. **Confirm hostname binding:**
   ```bash
   opencode web --hostname 0.0.0.0 --port 4096
   ```

### Page Loads but Authentication Fails

1. **Check password is set:**
   ```bash
   echo $OPENCODE_SERVER_PASSWORD
   ```

2. **Restart with fresh credentials:**
   ```bash
   # Kill existing server (Ctrl+C)
   # Restart with new password
   OPENCODE_SERVER_PASSWORD=new-password opencode web --hostname 0.0.0.0 --port 4096
   ```

### Cannot Find PC's IP Address

```bash
# All methods to find your IP:
hostname -I           # Linux/Mac
ipconfig              # Windows
curl ifconfig.me      # Public IP (internet)
```

### Slow Performance on Android

1. Use WiFi instead of mobile data
2. Reduce terminal refresh rate in OpenCode settings
3. Close other apps on Android

---

## 📱 Android Keyboard Shortcuts

For better mobile typing:

| Shortcut | Purpose |
|----------|---------|
| `Ctrl + C` | Copy |
| `Ctrl + V` | Paste |
| `Ctrl + /` | Cancel/Stop |
| `Long-press` | Show context menu |

---

## 🎮 Useful Chat Commands

| Command | Description |
|---------|-------------|
| `/help` | Show all commands |
| `/continue` | Resume last session |
| `/fork` | Fork current session |
| `/switch <agent>` | Change agent (build/plan) |
| `/model <name>` | Switch AI model |
| `/clear` | Clear chat history |
| `/exit` | Close session |

---

## 🔒 Security Best Practices

### Do:
- ✅ Use strong passwords
- ✅ Enable SSH key authentication
- ✅ Change default SSH port
- ✅ Limit SSH to specific users
- ✅ Use VPN instead of port forwarding if possible

### Don't:
- ❌ Use simple passwords like "password123"
- ❌ Forward port 22 (default SSH) directly
- ❌ Leave OpenCode running 24/7 without password
- ❌ Share your public IP with strangers

---

## 📞 Quick Reference Card

### Local Network Access
```
PC:  opencode web --hostname 0.0.0.0 --port 4096
Android Browser: http://192.168.X.X:4096
```

### Remote Access (SSH Tunnel)
```
Android SSH:  ssh -L 4096:localhost:4096 user@home-ip -p 2222
Android Browser: http://localhost:4096
```

### Common Issues
| Problem | Solution |
|---------|----------|
| Can't connect | Check firewall rules |
| Auth failed | Verify password |
| Slow | Use WiFi, not mobile data |
| Server down | Restart with `opencode web` |

---

## 📚 Related Files

- [AGENTS.md](../AGENTS.md) - OpenCode operational guide
- [POC_ROADMAP.md](../POC_ROADMAP.md) - Project roadmap

---

## 🆘 Support

If issues persist:
1. Check OpenCode docs: https://opencode.ai/docs/
2. Check GitHub issues: https://github.com/anomalyco/opencode/issues
3. Review session logs in `80-Sessions/`

---

*Last updated: 2026-02-11*
*Guide version: 1.0*
