import os
import sys
import requests

TOKEN = os.getenv("BOT_TOKEN")
WEBHOOK_SECRET = os.getenv("WEBHOOK_SECRET")

if not TOKEN:
    raise RuntimeError("BOT_TOKEN is not set")

if len(sys.argv) < 2:
    raise RuntimeError(
        "Usage: python set_webhook.py https://your-project.vercel.app"
    )

BASE_URL = sys.argv[1].rstrip("/")
WEBHOOK_URL = BASE_URL + "/webhook"

response = requests.post(
    f"https://api.telegram.org/bot{TOKEN}/setWebhook",
    json={
        "url": WEBHOOK_URL,
        "secret_token": WEBHOOK_SECRET,
        "allowed_updates": [
            "message",
            "channel_post",
            "callback_query"
        ]
    },
    timeout=20
)

print(response.json())