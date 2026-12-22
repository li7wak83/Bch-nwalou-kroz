
import os
import urllib.request
import urllib.parse
import json

BOT_TOKEN = os.getenv("TELEGRAM_BOT_TOKEN")
CHAT_ID = os.getenv("TELEGRAM_CHAT_ID")

def send_alert(message):
    if not BOT_TOKEN or not CHAT_ID:
        print("Telegram credentials are missing")
        return

    url = f"https://api.telegram.org/bot{BOT_TOKEN}/sendMessage"
    data = urllib.parse.urlencode({
        "chat_id": CHAT_ID,
        "text": message
    }).encode()

    try:
        request = urllib.request.Request(url, data=data)
        with urllib.request.urlopen(request, timeout=15) as response:
            print(response.read().decode())
    except Exception as error:
        print("Telegram error:", error)

if __name__ == "__main__":
    send_alert(
        "🤖 Kick Giveaway Hunter AI is connected!"
    )
