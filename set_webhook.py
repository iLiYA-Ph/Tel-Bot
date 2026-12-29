
import os
import requests

TOKEN = os.getenv("BOT_TOKEN")
WEBHOOK_SECRET = os.getenv("WEBHOOK_SECRET")

BASE_URL = "https://tel-bot-ph-git-main-iliya-ph.vercel.app"
WEBHOOK_URL = BASE_URL + "/webhook"

if not TOKEN:
    raise RuntimeError("BOT_TOKEN is not set")

if not WEBHOOK_SECRET:
    raise RuntimeError("WEBHOOK_SECRET is not set")

# تنظیم Webhook
response = requests.post(
    f"https://api.telegram.org/bot{TOKEN}/setWebhook",
    json={
        "url": WEBHOOK_URL,
        "secret_token": WEBHOOK_SECRET,
        "drop_pending_updates": True,
        "allowed_updates": [
            "message",
            "channel_post",
            "callback_query"
        ]
    },
    timeout=20
)

print("Set Webhook:")
print(response.json())

# بررسی وضعیت Webhook
info = requests.get(
    f"https://api.telegram.org/bot{TOKEN}/getWebhookInfo",
    timeout=20
)

print("\nWebhook Info:")
print(info.json())