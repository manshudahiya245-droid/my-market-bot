import telebot
import requests
import os
import time

# Render par variables set karne honge
TOKEN = os.getenv('BOT_TOKEN')
NEWS_API_KEY = os.getenv('NEWS_API_KEY')

bot = telebot.TeleBot(TOKEN)

@bot.message_handler(commands=['start'])
def send_welcome(message):
    bot.reply_to(message, "Market News Bot Live Hai! Main har ghante news bhejunga.")

def get_market_news():
    url = f'https://newsapi.org/v2/everything?q=stock-market&apiKey={NEWS_API_KEY}'
    response = requests.get(url).json()
    articles = response.get('articles', [])[:5]
    news_text = "📊 *Latest Market News:*\n\n"
    for art in articles:
        news_text += f"🔹 {art['title']}\n[Read More]({art['url']})\n\n"
    return news_text

# Bot ko 24/7 chalane ke liye loop
if name == "main":
    print("Bot is starting...")
    bot.infinity_polling()
