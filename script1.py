import telebot
import math
TOKEN = '8528411175:AAE80deCqhYAIL725IdTrsoPRiv7ghxs_rs'

bot = telebot.TeleBot(TOKEN)

user_data = {}

@bot.message_handler(commands=['start'])
def send_welcome(message):
    chat_id = message.chat.id
    user_data[chat_id] = {}
    bot.send_message(chat_id, "Введите период обращения планеты в годах (T):")

@bot.message_handler(func=lambda message: True)
def handle_all_messages(message):
    chat_id = message.chat.id
    text = message.text.strip()

    if chat_id not in user_data:
        bot.send_message(chat_id, "Сначала введите /start")
        return

    try:
        value = float(text)
        if value <= 0:
            bot.send_message(chat_id, "Введите положительное число!")
            return
    except ValueError:
        bot.send_message(chat_id, "Пожалуйста, введите число.")
        return

    user_session = user_data[chat_id]

    if "T" not in user_session:
        user_session["T"] = value
        bot.send_message(chat_id, "Введите массу звезды в массах солнцах (M):")
    else:
        T = user_session["T"]
        M = value

        G = 6.67430e-11

        a_cubed = (G * M * 2 * (10 ** 30) * (T*365*24*60*60) ** 2) / (4 * math.pi ** 2)
        a = a_cubed ** (1/3)

        kepler_constant = ((T * 365 * 24 * 60 * 60) ** 2) / (a ** 3)

        v = math.sqrt(G * M * 2 * (10 ** 30) / a)

        result_text = (
            f" **Результаты расчета:**\n\n"
            f"• Большая полуось орбиты (a) = {a:.3e} м\n"
            f"• Константа Кеплера (T²/a³) = {kepler_constant:.3e} с²/м³\n"
            # f"• Теоретическая константа = {4 * math.pi ** 2 / (G * M):.3e} с²/м³\n"
            f"• Орбитальная скорость = {v:.3e} м/с\n"
            f"• Угловая скорость = {2 * math.pi / (T * 365 * 24 * 60 * 60):.3e} рад/с"
        )
        bot.send_message(chat_id, result_text, parse_mode='Markdown')

        del user_data[chat_id]

if __name__ == '__main__':
    print("Бот запущен.")
    bot.infinity_polling()
