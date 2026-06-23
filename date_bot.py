import telebot
import os
from telebot import types
from datetime import datetime

TOKEN = os.environ.get("TOKEN")
ADMIN_ID = 8088280719

bot = telebot.TeleBot(TOKEN)
waiting_for_city = {}

# -------------------------
# ЛОГИРОВАНИЕ
# -------------------------

def notify_admin(user, step, answer=""):
    try:
        text = (
            f"⭐ Новый шаг\n\n"
            f"Имя: {user.first_name}\n"
            f"ID: {user.id}\n"
            f"Этап: {step}\n"
        )
        if answer:
            text += f"Ответ: {answer}"
        bot.send_message(ADMIN_ID, text)
    except Exception as e:
        print("Ошибка отправки админу:", e)


def save_log(user, step, answer=""):
    with open("answers.txt", "a", encoding="utf-8") as f:
        f.write(
            f"{datetime.now()} | "
            f"{user.first_name} | "
            f"{user.id} | "
            f"{step} | "
            f"{answer}\n"
        )


def track(user, step, answer=""):
    save_log(user, step, answer)
    notify_admin(user, step, answer)

# -------------------------
# START
# -------------------------

@bot.message_handler(commands=["start"])
def start(message):

    track(message.from_user, "START")

    markup = types.InlineKeyboardMarkup()
    markup.add(
        types.InlineKeyboardButton(
            "🩺 Открыть карту пациента",
            callback_data="case"
        )
    )

    bot.send_message(
        message.chat.id,
        """
⚠️ Экстренный консилиум

Секретное сообщение для Ситоры ⭐.

Нам срочно нужна помощь студентки 4 курса меда.

В кардиохирургию поступил необычный случай.

Уровень доступа: высокий.
        """,
        reply_markup=markup
    )

# -------------------------
# CALLBACKS
# -------------------------

@bot.callback_query_handler(func=lambda call: True)
def callback(call):

    chat_id = call.message.chat.id
    msg_id = call.message.message_id

    # Карта пациента
    if call.data == "case":

        track(call.from_user, "Карта пациента")

        markup = types.InlineKeyboardMarkup()
        markup.add(
            types.InlineKeyboardButton(
                "🔍 Изучить симптомы",
                callback_data="symptom1"
            )
        )

        bot.edit_message_text(
            """
📋 Карта пациента

Пациент №2026

Возраст: неизвестен

Диагноз: не установлен

Основная жалоба:

Не может перестать думать об одной звезде ⭐
            """,
            chat_id,
            msg_id,
            reply_markup=markup
        )

    # Симптом 1
    elif call.data == "symptom1":

        track(call.from_user, "Симптом 1")

        markup = types.InlineKeyboardMarkup()
        markup.add(
            types.InlineKeyboardButton(
                "➡️ Дальше",
                callback_data="symptom2"
            )
        )

        bot.edit_message_text(
            """
🫀 Симптом №1

Несколько раз пытался написать сообщение.
            """,
            chat_id,
            msg_id,
            reply_markup=markup
        )

    # Симптом 2
    elif call.data == "symptom2":

        track(call.from_user, "Симптом 2")

        markup = types.InlineKeyboardMarkup()
        markup.add(
            types.InlineKeyboardButton(
                "➡️ Дальше",
                callback_data="symptom3"
            )
        )

        bot.edit_message_text(
            """
🫀 Симптом №2

Почему-то не смог придумать нормальный повод.
            """,
            chat_id,
            msg_id,
            reply_markup=markup
        )

    # Симптом 3
    elif call.data == "symptom3":

        track(call.from_user, "Симптом 3")

        markup = types.InlineKeyboardMarkup()
        markup.add(
            types.InlineKeyboardButton(
                "🧪 Провести анализ",
                callback_data="analysis"
            )
        )

        bot.edit_message_text(
            """
🫀 Симптом №3

Симптомы продолжаются уже около 20 дней.
            """,
            chat_id,
            msg_id,
            reply_markup=markup
        )

    # Анализ
    elif call.data == "analysis":

        track(call.from_user, "Анализ")

        markup = types.InlineKeyboardMarkup()
        markup.add(
            types.InlineKeyboardButton(
                "⭐ Судьба",
                callback_data="movie_destiny"
            )
        )
        markup.add(
            types.InlineKeyboardButton(
                "❤️ Любовь",
                callback_data="movie_love"
            )
        )
        markup.add(
            types.InlineKeyboardButton(
                "✨ Люди, которые меняют жизнь друг друга",
                callback_data="movie_people"
            )
        )

        bot.edit_message_text(
            """
Для уточнения диагноза ответьте на вопрос.

Что общего между:

⭐ Виноваты звезды

❤️ До встречи с тобой
            """,
            chat_id,
            msg_id,
            reply_markup=markup
        )

    # Ответ на вопрос про фильмы
    elif call.data.startswith("movie_"):

        answers = {
            "movie_destiny": "Судьба",
            "movie_love": "Любовь",
            "movie_people": "Люди меняют жизнь друг друга"
        }

        track(
            call.from_user,
            "Ответ на вопрос",
            answers[call.data]
        )

        markup = types.InlineKeyboardMarkup()
        markup.add(
            types.InlineKeyboardButton(
                "📡 Показать результат",
                callback_data="star"
            )
        )

        bot.edit_message_text(
            """
Выполняется поиск...

🔎 Поиск...
🔎 Поиск...
🔎 Поиск...

Обнаружена связь.
            """,
            chat_id,
            msg_id,
            reply_markup=markup
        )

    # Найдена звезда
    elif call.data == "star":

        track(call.from_user, "Найдена звезда")

        markup = types.InlineKeyboardMarkup()
        markup.add(
            types.InlineKeyboardButton(
                "🙂 Продолжить",
                callback_data="truth"
            )
        )

        bot.edit_message_text(
            """
⭐ Найдена одна звезда

Имя:

С И Т О Р А
            """,
            chat_id,
            msg_id,
            reply_markup=markup
        )

    # Правда
    elif call.data == "truth":

        track(call.from_user, "Признание")

        markup = types.InlineKeyboardMarkup()
        markup.add(
            types.InlineKeyboardButton(
                "📂 Последний вопрос",
                callback_data="final_question"
            )
        )

        bot.edit_message_text(
            """
Если честно...

Никакого пациента не существовало.

И расследования тоже.

Это был просто мой самый сложный способ сказать:

"Привет."
            """,
            chat_id,
            msg_id,
            reply_markup=markup
        )

    # Последний вопрос
    elif call.data == "final_question":

        track(call.from_user, "Последний вопрос")

        markup = types.InlineKeyboardMarkup()
        markup.add(
            types.InlineKeyboardButton(
                "🇮🇹 Венеция",
                callback_data="city_venice"
            )
        )
        markup.add(
            types.InlineKeyboardButton(
                "🇪🇸 Барселона",
                callback_data="city_barcelona"
            )
        )
        markup.add(
            types.InlineKeyboardButton(
                "✍️ Свой вариант",
                callback_data="write_city"
            )
        )

        bot.edit_message_text(
            """
Но перед закрытием дела остался один нерешенный вопрос.

Когда-то мы так и не определились с ответом 😄

Если бы пришлось выбирать место для медового месяца...

Какой город выбрала бы ты?
            """,
            chat_id,
            msg_id,
            reply_markup=markup
        )

    elif call.data == "city_venice":

        track(call.from_user, "ФИНАЛЬНЫЙ ГОРОД", "Венеция")

        bot.edit_message_text(
            """
🏙 Город выбран:

Венеция 🇮🇹

Спасибо, что прошла этот маленький квест.

Надеюсь, он хоть немного поднял тебе настроение.

Желаю тебе легкой практики,
спокойных пациентов
и хорошего дня.

До скорой встречи, Ситора ⭐
            """,
            chat_id,
            msg_id
        )

    elif call.data == "city_barcelona":

        track(call.from_user, "ФИНАЛЬНЫЙ ГОРОД", "Барселона")

        bot.edit_message_text(
            """
🏙 Город выбран:

Барселона 🇪🇸

Спасибо, что прошла этот маленький квест.

Надеюсь, он хоть немного поднял тебе настроение.

Желаю тебе легкой практики,
спокойных пациентов
и хорошего дня.

До скорой встречи, Ситора ⭐
            """,
            chat_id,
            msg_id
        )

    elif call.data == "write_city":

        waiting_for_city[chat_id] = True

        bot.edit_message_text(
            """
Отлично 🙂

Напиши название города одним сообщением.
            """,
            chat_id,
            msg_id
        )


# -------------------------
# ОБРАБОТЧИК ВВОДА ГОРОДА
# -------------------------

@bot.message_handler(func=lambda message: message.chat.id in waiting_for_city)
def get_city(message):

    city = message.text.strip()

    track(
        message.from_user,
        "ФИНАЛЬНЫЙ ГОРОД",
        city
    )

    waiting_for_city.pop(message.chat.id, None)

    bot.send_message(
        message.chat.id,
        f"""
🏙 Город зафиксирован:

{city}

Спасибо, что прошла этот маленький квест.

Надеюсь, он хоть немного поднял тебе настроение.

Желаю тебе легкой практики,
спокойных пациентов
и хорошего дня.

До скорой встречи, Ситора ⭐
"""
    )


print("Бот запущен...")
bot.infinity_polling()