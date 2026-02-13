@echo off
REM KLM V2 Discord - Simple Token Test

echo.
echo ========================================
echo   Discord Bot Token Test
echo ========================================
echo.

REM Get token
set /p TOKEN="Paste Bot Token: "

echo.
echo Testing token...
echo.

python -c "
import aiohttp, asyncio

TOKEN = '%TOKEN%'

async def test():
    try:
        async with aiohttp.ClientSession(headers={'Authorization': 'Bot ' + TOKEN}) as s:
            r = await s.get('https://discord.com/api/v10/users/@me')
            print('Status:', r.status)
            if r.status == 200:
                u = await r.json()
                print('SUCCESS! Bot:', u['username'], '#', u['discriminator'])
            else:
                print('FAILED - Check your token')
                print('Go to: https://discord.com/developers/applications')
    except Exception as e:
        print('Error:', e)

asyncio.run(test())
"

echo.
pause
