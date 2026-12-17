import telebot
# from telebot import types

TELEBOT_TOKEN = "9070754414:AAGmZAiOEvzBUIJ7HPghwmahIpJ5cks"
bot = telebot.TeleBot(TELEBOT_TOKEN)


@bot.message_handler(commands=["start"])
def start_message(message):
    bot.send_message(message.chat.id, "привет")


@bot.message_handler(commands=["hello"])
def hello_message(message):
    bot.send_message(message.chat.id, "hello")


@bot.message_handler(content_types=["text"])
def message_reply(message):
    if message.text == "анекд":
        markup = types.ReplyKeyboardMarkup(resize_keyboard=True)
        item1 = types.KeyboardButton("кнопка2")
        markup.add(item1)
        bot.send_message(
            message.chat.id,
            "выберите что вам надо",
            reply_markup=markup,
        )


bot.infinity_polling()
