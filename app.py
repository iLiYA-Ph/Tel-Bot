
import os
import random

import telebot
from flask import Flask, request, abort

# دریافت تنظیمات از Environment Variables
TOKEN = os.getenv("BOT_TOKEN")
WEBHOOK_SECRET = os.getenv("WEBHOOK_SECRET")

if not TOKEN:
    raise RuntimeError("BOT_TOKEN is not configured")

bot = telebot.TeleBot(TOKEN)
app = Flask(__name__)

# محتوای ربات
CONTENT = {
    "motivation": [
        "موفقیت حاصل تلاش‌های کوچک و مداوم است. 💪",
        "هیچ وقت برای شروع دوباره دیر نیست. 🌱",
        "به خودت ایمان داشته باش؛ تو قوی‌تر از چیزی هستی که فکر می‌کنی. ❤️"
    ],

    "joke": [
        "معلم: چرا مشقاتو ننوشتی؟\nدانش‌آموز: چون خودکارم افسرده بود! 😂",
        "به یکی گفتن چرا انقدر تنبلی؟ گفت: چون فعالیت انرژی می‌بره! 🤣",
        "رفتم دکتر گفت استرس داری؟ گفتم نه، فقط اینترنت ندارم! 😂"
    ],

    "fal": [
        "✨ فال تو:\nبه زودی اتفاقی خوشحال‌کننده در زندگی‌ات رخ خواهد داد.",
        "🌙 فال تو:\nزمان آن رسیده که به آرزوهای قدیمی‌ات دوباره فکر کنی.",
        "🍀 فال تو:\nیک خبر خوب در راه است. صبور باش و امیدت را از دست نده."
    ],

    "hi": [
        "میگن عشق آدمو کور می‌کنه... پس چرا هر بار می‌بینمت دلم می‌خواد چشمامو بازتر کنم؟ 😂❤️",
        "رابطه ما مثل وای‌فای ضعیفه... هرچی نزدیک‌تر می‌شم، ارتباطمون قوی‌تر می‌شه! 🤣",
        "میگن شب‌ها قبل خواب به چیزای قشنگ فکر کن... خب من دیگه نمی‌تونم بخوابم! 😏",
        "تو اگه امتحان بودی، من بدون خوندن می‌رفتم سر جلسه... چون می‌دونم قراره بیفتم تو دام عشقت! 😂",
        "من آدم هیزی نیستم... فقط چشمام وقتی چیزای قشنگ می‌بینن، خودشون زوم می‌کنن! 👀🤣"
    ]
}

# ارسال پیام با قابلیت ریپلای
def send_message(chat_id, text, reply_markup=None, reply_to_message_id=None):

    bot.send_message(
        chat_id,
        text,
        reply_markup=reply_markup,
        reply_to_message_id=reply_to_message_id
    )


# منوی اصلی
def send_menu(message):

    keyboard = telebot.types.InlineKeyboardMarkup()

    keyboard.add(
        telebot.types.InlineKeyboardButton(
            "✨ جملات انگیزشی",
            callback_data="motivation"
        )
    )

    keyboard.row(
        telebot.types.InlineKeyboardButton(
            "😂 جوک",
            callback_data="joke"
        ),
        telebot.types.InlineKeyboardButton(
            "🔮 فال",
            callback_data="fal"
        )
    )

    send_message(
        message.chat.id,
        "سلام! به ربات ما خوش اومدی ❤️\n\n"
        "یکی از گزینه‌های زیر رو انتخاب کن:",
        keyboard,
        message.message_id
    )


# ارسال محتوای تصادفی با ریپلای
def send_random_content(message, content_type):

    items = CONTENT.get(content_type)

    if not items:
        return

    random_item = random.choice(items)

    send_message(
        message.chat.id,
        random_item,
        reply_to_message_id=message.message_id
    )


# پردازش دستورات ربات
def handle_message(message):

    if not message.text:
        return

    command = message.text.strip().split()[0]
    command = command.split("@")[0].lower()

    chat_id = message.chat.id
    message_id = message.message_id

    if command == "/start":

        send_menu(message)

    elif command == "/help":

        send_message(
            chat_id,
            "📚 راهنمای ربات\n\n"
            "/start - منوی اصلی\n"
            "/motivation - جمله انگیزشی\n"
            "/joke - جوک تصادفی\n"
            "/fal - فال تصادفی\n"
            "/call - شماره تلفن 😂\n"
            "/hi - شوخی و شیطنت 😏\n"
            "/help - راهنما",
            reply_to_message_id=message_id
        )

    elif command == "/motivation":

        send_random_content(message, "motivation")

    elif command == "/joke":

        send_random_content(message, "joke")

    elif command == "/fal":

        send_random_content(message, "fal")

    elif command == "/call":

        send_message(
            chat_id,
            "شماره نمیدم دوست دختر دارم🚫💅🔪",
            reply_to_message_id=message_id
        )

    elif command == "/hi":

        send_random_content(message, "hi")


# پردازش کلیک دکمه‌ها
def handle_callback(call):

    bot.answer_callback_query(call.id)

    content_type = call.data

    if content_type not in CONTENT:
        return

    if call.message:

        # پیام اصلی منو را پیدا می‌کنیم
        chat_id = call.message.chat.id

        send_message(
            chat_id,
            random.choice(CONTENT[content_type]),
            reply_to_message_id=call.message.message_id
        )


# صفحه اصلی برای تست
@app.route("/", methods=["GET"])
def home():

    return "Bot is running!"


# دریافت آپدیت‌های تلگرام
@app.route("/webhook", methods=["POST"])
def webhook():

    if WEBHOOK_SECRET:

        received_secret = request.headers.get(
            "X-Telegram-Bot-Api-Secret-Token"
        )

        if received_secret != WEBHOOK_SECRET:
            abort(403)

    try:

        update = telebot.types.Update.de_json(
            request.get_data().decode("utf-8")
        )

        if update.message:
            handle_message(update.message)

        elif update.channel_post:
            handle_message(update.channel_post)

        elif update.callback_query:
            handle_callback(update.callback_query)

    except Exception as error:

        print("Webhook error:", error)

    return "OK", 200
