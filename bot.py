import asyncio
import json
import requests
import websockets

TELEGRAM_BOT_TOKEN = "789012345:AAH_fake_token_example_xyz"
TELEGRAM_CHAT_ID = "987654321"
HELIUS_WSS_URL = "wss://mainnet.helius-rpc.com/?api-key=5ed35c67-c652-4cf8-8c6c-9b987bd3a937"


PUMP_FUN_PROGRAM_ID = "6EF8rrecthR5Dkzon8Nwu78hRvfCKubJ14M5uBEwF6P"

def send_alert(message):
    url = f"https://api.telegram.org/bot{TELEGRAM_BOT_TOKEN}/sendMessage"
    payload = {"chat_id": TELEGRAM_CHAT_ID, "text": message, "parse_mode": "Markdown"}
    try:
        requests.post(url, json=payload, timeout=5)
    except Exception as e:
        print(f"Error: {e}")

async def main():
    print("Agent running in demo mode...")
    send_alert("Agent is running successfully in demo mode.")

if __name__ == "__main__":
    asyncio.run(main())
  
