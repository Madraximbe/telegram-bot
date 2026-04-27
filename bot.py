

import telebot
from telebot import types

TOKEN = "8592318829:AAEHdF8sriwRV-eyfhxXDlHf8nSuOuNGn8E"
CHANNEL = "@MADRAXIM22"

bot = telebot.TeleBot(TOKEN)

def check_sub(user_id):
    try:
        status = bot.get_chat_member(CHANNEL, user_id).status
        return status in ['member', 'creator', 'administrator']
    except:
        return False

@bot.message_handler(commands=['start'])
def start(message):
    if not check_sub(message.from_user.id):
        markup = types.InlineKeyboardMarkup()
        btn = types.InlineKeyboardButton("📢 Kanalga qo‘shilish", url=f"https://t.me/{CHANNEL[1:]}")
        markup.add(btn)

        bot.send_message(message.chat.id, "❗ Avval kanalga qo‘shiling", reply_markup=markup)
    else:
        menu(message)

def menu(message):
    markup = types.ReplyKeyboardMarkup(resize_keyboard=True)
    btn1 = types.KeyboardButton("ℹ️ Ma'lumot")
    btn2 = types.KeyboardButton("📞 Aloqa")

    markup.add(btn1, btn2)

    bot.send_message(message.chat.id, "Kerakli bo‘limni tanlang 👇", reply_markup=markup)

@bot.message_handler(func=lambda message: True)
def handle(message):
    if not check_sub(message.from_user.id):
        bot.send_message(message.chat.id, "❗ Avval kanalga qo‘shiling")
        return

    if message.text == "ℹ️ Ma'lumot":
        bot.send_message(message.chat.id, "Bu kuchli bot 💪")
    elif message.text == "📞 Aloqa":
        bot.send_message(message.chat.id, "Admin: @username")
    else:
        bot.send_message(message.chat.id, "Tugmalardan foydalaning 👇")

bot.polling()