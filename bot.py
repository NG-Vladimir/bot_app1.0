import telebot
import requests
from telebot.types import (InlineKeyboardMarkup, InlineKeyboardButton, 
                          WebAppInfo, ReplyKeyboardMarkup, KeyboardButton)

BOT_TOKEN = "8436446928:AAE1SM7nVHNpSTYT6-yO4LFMA2NxC8vSqeM"  # ЗАМЕНИ НА СВОЙ ТОКЕН!
API_URL = "http://localhost:5000/api"  # Адрес нашего посредника

bot = telebot.TeleBot(BOT_TOKEN)

# Функция получить события от посредника
def get_events_from_api():
    try:
        response = requests.get(f"{API_URL}/events")
        return response.json()
    except:
        return []

# Функция добавить событие через посредника
def add_event_via_api(event_data):
    try:
        response = requests.post(f"{API_URL}/events", json=event_data)
        return response.json()
    except:
        return {"status": "error"}

# Главное меню
def main_menu():
    markup = ReplyKeyboardMarkup(resize_keyboard=True)
    markup.add(KeyboardButton("📱 Открыть приложение"))
    markup.add(KeyboardButton("📅 События"), KeyboardButton("👥 Домашки"))
    markup.add(KeyboardButton("❤️ Пожертвовать"), KeyboardButton("ℹ️ О нас"))
    markup.add(KeyboardButton("⚙️ Команда служения"))  # Только для лидеров
    return markup

@bot.message_handler(commands=['start'])
def start_command(message):
    welcome_text = """
*Добро пожаловать в INLIFE Church!* 🌟

*Нажми «Открыть приложение» для полного доступа!* 📱
    """
    
    bot.send_message(
        message.chat.id,
        welcome_text,
        reply_markup=main_menu(),
        parse_mode='Markdown'
    )

@bot.message_handler(commands=['app'])
def app_command(message):
    markup = InlineKeyboardMarkup()
    web_app = WebAppInfo(url="https://YOUR_USERNAME.github.io/telegram-mini-app")  # ЗАМЕНИ НА СВОЙ URL
    button = InlineKeyboardButton("🚀 Открыть INLIFE App", web_app=web_app)
    markup.add(button)
    
    bot.send_message(
        message.chat.id,
        "Нажми кнопку ниже чтобы открыть приложение:",
        reply_markup=markup
    )

# Команда для добавления события (только для лидеров)
@bot.message_handler(commands=['add_event'])
def add_event_command(message):
    # Проверяем что это лидер
    if message.from_user.username not in ['NG_VLADIMIR', 'Joyliana']:
        bot.send_message(message.chat.id, "Эта команда только для команды служения")
        return
    
    # Спрашиваем данные о событии
    msg = bot.send_message(message.chat.id, "Введите дату события (например: 7 ноября, пятница · 19:00):")
    bot.register_next_step_handler(msg, process_date_step)

def process_date_step(message):
    date = message.text
    msg = bot.send_message(message.chat.id, "Введите название события:")
    bot.register_next_step_handler(msg, process_title_step, date)

def process_title_step(message, date):
    title = message.text
    msg = bot.send_message(message.chat.id, "Введите место события:")
    bot.register_next_step_handler(msg, process_location_step, date, title)

def process_location_step(message, date, title):
    location = message.text
    
    # Создаём событие
    event_data = {
        "date": date,
        "title": title,
        "location": location,
        "type": "event"
    }
    
    # Отправляем посреднику
    result = add_event_via_api(event_data)
    
    if result.get('status') == 'success':
        bot.send_message(message.chat.id, f"✅ Событие добавлено!\n\n{title}\n{date}\n{location}")
    else:
        bot.send_message(message.chat.id, "❌ Ошибка при добавлении события")

# Обработчики кнопок меню
@bot.message_handler(func=lambda message: message.text == "📱 Открыть приложение")
def open_app(message):
    markup = InlineKeyboardMarkup()
    web_app = WebAppInfo(url="https://YOUR_USERNAME.github.io/telegram-mini-app")  # ЗАМЕНИ НА СВОЙ URL
    button = InlineKeyboardButton("📱 Запустить INLIFE App", web_app=web_app)
    markup.add(button)
    
    bot.send_message(
        message.chat.id,
        "Запустите приложение для доступа ко всем функциям:",
        reply_markup=markup
    )

@bot.message_handler(func=lambda message: message.text == "📅 События")
def events_command(message):
    events = get_events_from_api()
    
    if not events:
        bot.send_message(message.chat.id, "Пока нет событий")
        return
    
    events_text = "*📅 Ближайшие события INLIFE:*\n\n"
    for event in events[:5]:  # Показываем первые 5 событий
        events_text += f"*{event['date']}*\n"
        events_text += f"📍 {event['title']}\n"
        events_text += f"🏠 {event['location']}\n\n"
    
    bot.send_message(message.chat.id, events_text, parse_mode='Markdown')

@bot.message_handler(func=lambda message: message.text == "👥 Домашки")
def homegroups_command(message):
    homegroups_text = """
*👥 Домашние группы INLIFE*

*Лидеры домашних групп:*

👤 *Владимир* - @NG_VLADIMIR
👤 *Joyliana* - @Joyliana

*Для подробной информации напишите лидерам!*

*Ближайшая встреча:*
🗓 *6 ноября, четверг · 19:00*
🏠 Домашние группы у лидеров
    """
    
    bot.send_message(message.chat.id, homegroups_text, parse_mode='Markdown')

@bot.message_handler(func=lambda message: message.text == "⚙️ Команда служения")
def admin_command(message):
    # Проверяем что это лидер
    if message.from_user.username not in ['NG_VLADIMIR', 'Joyliana']:
        bot.send_message(message.chat.id, "Эта функция только для команды служения")
        return
    
    admin_text = """
*⚙️ Команда служения*

*Доступные команды:*
/add_event - добавить новое событие

*Откройте приложение для полного доступа к инструментам!* 📱
    """
    
    bot.send_message(message.chat.id, admin_text, parse_mode='Markdown')

@bot.message_handler(func=lambda message: True)
def handle_all_messages(message):
    if message.text.startswith('/'):
        bot.send_message(
            message.chat.id,
            "Используй кнопки меню или команды:\n/app - открыть приложение\n/start - главное меню",
            reply_markup=main_menu()
        )
    else:
        bot.send_message(
            message.chat.id,
            "Используй кнопки меню ниже для навигации 📱",
            reply_markup=main_menu()
        )

if __name__ == "__main__":
    print("🤖 INLIFE Bot запущен!")
    print("📍 Бот общается с посредником API")
    bot.polling(none_stop=True)