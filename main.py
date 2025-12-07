import telebot


bot = telebot.TeleBot('')
@bot.message_handler(commands=['start'])
def send_welcome(message):
    bot.reply_to(message, "Привет! Я твой Telegram бот. Напиши команду /hello, /bye, /links  ")

@bot.message_handler(commands=['hello'])
def send_hello(message):
    bot.reply_to(message, "Привет! Как дела?")

@bot.message_handler(commands=['bye'])
def send_bye(message):
    bot.reply_to(message, "Пока! Удачи!")

@bot.message_handler(commands=['links'])
def send_bye(message):
    bot.reply_to(message, PRESENTATIONS )

PRESENTATIONS = """'Введение в глобальное потепление',
                    'Основные понятия и причины изменения 
                    климата',
                    'https://example.com/presentation1.pdf' 
                    'Последствия глобального потепления',
                    'Как изменение климата влияет на планету',
                    'https://example.com/presentation2.pdf'
                    'Решения и меры борьбы',
                    'Что мы можем сделать для уменьшения 
                    последствий',
                    'https://example.com/presentation3.pdf'
                    'Статистика и данные',
                    'Цифры и факты о глобальном потеплении',
                    'https://example.com/presentation4.pdf'
                    'Будущее планеты',
                    'Прогнозы и сценарии развития',
                    'https://example.com/presentation5.pdf'""" 

bot.polling()









