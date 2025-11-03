import os
import threading
from flask import Flask
import telebot
from openai import OpenAI

app = Flask(name)

@app.route("/")
def index():
    return "OK", 200

def run_web():
    port = int(os.environ.get("PORT", 5000))
    # host 0.0.0.0 чтобы слушал со всех интерфейсов
    app.run(host="0.0.0.0", port=port)

# --- инициализация бота ---
TELEGRAM_TOKEN = os.environ["TELEGRAM_TOKEN"]
OPENAI_API_KEY = os.environ["OPENAI_API_KEY"]

bot = telebot.TeleBot(TELEGRAM_TOKEN)
client = OpenAI(api_key=OPENAI_API_KEY)

@bot.message_handler(func=lambda m: True)
def handle_message(message):
    # твоя логика
    bot.reply_to(message, "test")

# запускаем Flask в отдельном потоке, а polling в основном
if name == "main":
    threading.Thread(target=run_web).start()
    print("✅ Web server started on PORT, starting bot polling...")
    bot.polling()
import telebot
from openai import OpenAI

# 🔧 ВСТАВЬ СВОИ КЛЮЧИ
TELEGRAM_TOKEN = "8579398739:AAFohl-I9BYhtvgHnnHsHrAXwZoAeUnAsGs"
OPENAI_API_KEY = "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"

bot = telebot.TeleBot(TELEGRAM_TOKEN)
client = OpenAI(api_key=OPENAI_API_KEY)

@bot.message_handler(func=lambda message: True)
def handle_message(message):
    try:
        user_input = message.text
        response = client.chat.completions.create(
            model="gpt-5",
            messages=[
                {"role": "system", "content": "Ты — умный помощник ChatGPT."},
                {"role": "user", "content": user_input}
            ]
        )
        bot.reply_to(message, response.choices[0].message.content)
    except Exception as e:
        bot.reply_to(message, f"⚠️ Ошибка: {e}")

print("✅ Бот запущен! Открой Telegram и напиши своему боту.")
bot.polling()