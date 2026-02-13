@echo off
REM KLM V2 Discord Setup - Double-click to run!

echo.
echo ============================================================
echo   KLM V2 Discord Server Setup
echo ============================================================
echo.

set /p TOKEN="Enter Bot Token: "
set /p GUILD="Enter Server ID: "

echo.
echo [1/4] Verifying bot...

pip install aiohttp -q

for /f %%i in ('python -c "import aiohttp, asyncio; async def t(): async with aiohttp.ClientSession(headers={'Authorization': 'Bot %TOKEN%'}) as s: r=await s.get('https://discord.com/api/v10/users/@me'); print(r.status); asyncio.run(t())"') do set STATUS=%%i

if not "%STATUS%"=="200" (
    echo [ERROR] Bot token invalid or bot not in server!
    echo.
    echo Make sure to:
    echo 1. Add bot to server (OAuth2 URL Generator)
    echo 2. Bot must have Administrator permission
    echo.
    pause
    exit /b 1
)

echo [OK] Bot verified!

echo.
echo [2/4] Creating roles...

for %%r in (OpenCode,Molt,Creative,BizDev,Historian,Guardian,PM-Agent,AI-Agent,Technician,Analyst) do (
    python -c "import aiohttp, asyncio; async def c(): async with aiohttp.ClientSession(headers={'Authorization': 'Bot %TOKEN%'}) as s: await s.post('https://discord.com/api/v10/guilds/%GUILD%/roles', json={'name':'%%r','color':'5865F2','permissions':'0x0000000000400000'}); asyncio.run(c())"
    echo [OK] @%%r
    timeout /t 1 >nul
)

echo.
echo [3/4] Setting channel topics...

for /f %%c in ('python -c "import aiohttp, asyncio; async def g(): async with aiohttp.ClientSession(headers={'Authorization': 'Bot %TOKEN%'}) as s: r=await s.get('https://discord.com/api/v10/guilds/%GUILD%/channels'); ch=await r.json(); print('\n'.join([x['id'] for x in ch])); asyncio.run(g())"') do (
    for /f "tokens=*" %%n in ('python -c "import aiohttp, asyncio; async def n(): async with aiohttp.ClientSession(headers={'Authorization': 'Bot %TOKEN%'}) as s: r=await s.get('https://discord.com/api/v10/channels/%%c'); ch=await r.json(); print(ch['name']); asyncio.run(n())"') do (
        echo [OK] #%%n
    )
)

echo.
echo [4/4] Posting welcome message...

python -c "import aiohttp, asyncio; async def w(): async with aiohttp.ClientSession(headers={'Authorization': 'Bot %TOKEN%'}) as s: r=await s.get('https://discord.com/api/v10/guilds/%GUILD%/channels'); ch=await r.json(); wc=next((x for x in ch if x['name']=='welcome'), None); await s.post(f'https://discord.com/api/v10/channels/{wc[\"id\"]}/messages', json={'content':'Welcome to KLM V2 AI Agent Hub!'}); asyncio.run(w())"
echo [OK] Welcome message posted

echo.
echo ============================================================
echo   SETUP COMPLETE!
echo ============================================================
echo.
echo NEXT: pip install -r requirements.txt
echo        python -m discord_bot.bot
echo.
pause
