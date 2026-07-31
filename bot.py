import asyncio
import json
import requests
import websockets

TELEGRAM_BOT_TOKEN = "789012345:AAH_fake_token_example_xyz"
TELEGRAM_CHAT_ID = "987654321"
HELIUS_WSS_URL = "wss://mainnet.helius-rpc.com/?api-key=5ed35c67-c652-4cf8-8c6c-9b987bd3a937"
PUMP_FUN_PROGRAM_ID = "6EF8rrecthR5Dkzon8Nwu78hRvfCKubJ14M5uBEwF6P"

def send_alert(message):
    if "fake_token" in TELEGRAM_BOT_TOKEN:
        print(f"[Simulation Alert]: {message}")
        return
    url = f"https://api.telegram.org/bot{TELEGRAM_BOT_TOKEN}/sendMessage"
    payload = {"chat_id": TELEGRAM_CHAT_ID, "text": message, "parse_mode": "Markdown"}
    try:
        requests.post(url, json=payload, timeout=5)
    except Exception as e:
        print(f"Error: {e}")

async def listen_pump_fun():
    async with websockets.connect(HELIUS_WSS_URL) as websocket:
        subscription_payload = {
            "jsonrpc": "2.0",
            "id": 1,
            "method": "logsSubscribe",
            "params": [
                {"mentions": [PUMP_FUN_PROGRAM_ID]},
                {"commitment": "processed"}
            ]
        }
        await websocket.send(json.dumps(subscription_payload))
        print("Connected to Helius WebSocket. Listening for Pump.fun events...")
        send_alert("Agent connected to Helius WebSocket successfully.")

        async for message in websocket:
            data = json.loads(message)
            if "params" in data:
                result = data["params"].get("result", {})
                value = result.get("value", {})
                signature = value.get("signature")
                logs = value.get("logs", [])
                
                print(f"New transaction signature: {signature}")
                for log in logs:
                    if "InitializeMint" in log or "create" in log.lower():
                        alert_msg = f"New Token Activity Detected!\nSignature: `{signature}`"
                        send_alert(alert_msg)

if __name__ == "__main__":
    asyncio.run(listen_pump_fun())
    
