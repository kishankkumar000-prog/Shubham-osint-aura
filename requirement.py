# =========================================
#      PREMIUM TELEGRAM API CHECKER BOT
# =========================================

import requests
import telebot
from telebot.types import InlineKeyboardMarkup, InlineKeyboardButton
from datetime import datetime

# ================= CONFIG =================

BOT_TOKEN = "8575871386:AAGec0njJGJprC5qXBg-VAV86N_GJ3M7Wr4"

API_KEY = "toxicadminn"

API_URL = "https://api-making-sikhega.vercel.app/api"

ADMIN_ID = 7950028527

# ==========================================

bot = telebot.TeleBot(BOT_TOKEN, parse_mode="HTML")

# ================= START ==================

@bot.message_handler(commands=['start'])
def start(message):

    name = message.from_user.first_name

    text = f"""
<b>╔══════════════════╗
   PREMIUM API CHECKER
╚══════════════════╝</b>

👤 User : <code>{name}</code>
🆔 ID : <code>{message.chat.id}</code>

⚡ Fast Premium System
🛡️ Secure API Fetch
📋 Copy Result Button

<b>Send Any Number Example:</b>

<code>917870151515</code>
"""

    markup = InlineKeyboardMarkup()

    btn1 = InlineKeyboardButton(
        "🔥 Owner",
        url="https://t.me/"
    )

    btn2 = InlineKeyboardButton(
        "💎 Premium",
        callback_data="premium"
    )

    markup.row(btn1, btn2)

    bot.send_message(
        message.chat.id,
        text,
        reply_markup=markup
    )

# ================= CHECKER =================

@bot.message_handler(func=lambda msg: True)
def check_number(message):

    number = message.text.strip()

    wait = bot.send_message(
        message.chat.id,
        "⏳ Checking Number..."
    )

    try:

        url = f"{API_URL}?apikey={API_KEY}&query={number}"

        response = requests.get(url).text

        now = datetime.now().strftime("%H:%M:%S")

        result = f"""
<b>╔══════════════════╗
      API RESULT
╚══════════════════╝</b>

📱 Number :
<code>{number}</code>

📡 Response :
<code>{response}</code>

⏰ Time :
<code>{now}</code>

✅ Status : SUCCESS
"""

        markup = InlineKeyboardMarkup()

        copy_btn = InlineKeyboardButton(
            "📋 COPY RESULT",
            switch_inline_query=response
        )

        recheck_btn = InlineKeyboardButton(
            "🔄 RECHECK",
            callback_data=f"recheck|{number}"
        )

        markup.row(copy_btn)
        markup.row(recheck_btn)

        bot.delete_message(
            message.chat.id,
            wait.message_id
        )

        bot.send_message(
            message.chat.id,
            result,
            reply_markup=markup
        )

    except Exception as e:

        bot.send_message(
            message.chat.id,
            f"❌ Error:\n<code>{e}</code>"
        )

# ================= BUTTONS =================

@bot.callback_query_handler(func=lambda call: True)
def callback(call):

    data = call.data

    if data == "premium":

        bot.answer_callback_query(
            call.id,
            "🔥 Premium System Active",
            show_alert=True
        )

    elif data.startswith("recheck"):

        number = data.split("|")[1]

        url = f"{API_URL}?apikey={API_KEY}&query={number}"

        response = requests.get(url).text

        bot.edit_message_text(
            f"""
<b>🔄 RECHECKED RESULT</b>

📱 Number :
<code>{number}</code>

📡 Response :
<code>{response}</code>
""",
            call.message.chat.id,
            call.message.message_id,
            parse_mode="HTML"
        )

# ================= RUN =====================

print(" BOT RUNNING ")

bot.infinity_polling()