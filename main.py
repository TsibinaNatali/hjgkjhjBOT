import telebot

TELEBOT_TOKEN = "9070754414:AAGmZAiOEvzBUIJ7HPghwmahIpJ5cks"
bot = telebot.TeleBot(TELEBOT_TOKEN)


@bot.message_handler(commands=["start"])
def start_message(message):
    bot.send_message(message.chat.id, "привет")


@bot.message_handler(commands=["hello"])
def hello_message(message):
    bot.send_message(message.chat.id, "hello")


bot.infinity_polling()
