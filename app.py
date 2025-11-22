# app.py
import os
import requests
from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, MessageHandler, filters
import logging


logging.basicConfig(level=logging.INFO)


BOT_TOKEN = os.getenv("BOT_TOKEN")
HF_TOKEN = os.getenv("HF_TOKEN")
MODEL_ID = "meta-llama/Llama-3-8B-Instruct"


def generate_prediction():
url = f"https://api-inference.huggingface.co/models/{MODEL_ID}"
headers = {"Authorization": f"Bearer {HF_TOKEN}"}
prompt = (
"Сгенерируй короткое новогоднее предсказание в тёплом, дружелюбном стиле. "
"Не используй шаблоны вроде 'в новом году'. Сделай оригинально. Текст: "
)


try:
r = requests.post(url, headers=headers, json={"inputs": prompt}, timeout=30)
r.raise_for_status()
data = r.json()
if isinstance(data, list) and "generated_text" in data[0]:
text = data[0]["generated_text"]
elif isinstance(data, dict) and "generated_text" in data:
text = data["generated_text"]
else:
text = str(data)
return text.replace(prompt, "").strip()[:1000]
except Exception as e:
logging.exception("HF request failed")
return "Сегодня тебя ждёт маленькое чудо! 🎄✨"


async def start(update: Update, context):
await update.message.reply_text("Привет! Хочешь предсказание? Напиши любое слово 🎅✨")


async def message(update: Update, context):
await update.message.reply_text("Генерирую предсказание... ✨")
text = generate_prediction()
await update.message.reply_text(text)


def main():
if not BOT_TOKEN:
raise RuntimeError("BOT_TOKEN не задан в Secrets")
app = ApplicationBuilder().token(BOT_TOKEN).build()
app.add_handler(CommandHandler("start", start))
app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, message))
app.run_polling()


if __name__ == "__main__":
main()