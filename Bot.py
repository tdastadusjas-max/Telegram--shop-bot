import os
import telebot

TOKEN = os.getenv("BOT_TOKEN")
bot = telebot.TeleBot(TOKEN)

@bot.message_handler(commands=['start'])
def start(message):
    bot.reply_to(
        message,
        "Sveiki atvykę į mūsų parduotuvę! 🛍️\n"
        "Norėdami pamatyti prekes, rašykite /shop"
    )

@bot.message_handler(commands=['shop'])
def shop(message):
    bot.reply_to(message, "Parduotuvės katalogas ruošiamas!")

@bot.message_handler(commands=['help'])
def help_command(message):
    bot.reply_to(message, "Jei reikia pagalbos, susisiekite su administratoriumi.")

bot.infinity_polling()
