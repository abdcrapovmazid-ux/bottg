import logging
from aiogram import Bot, Dispatcher, types
from aiogram.types import ReplyKeyboardMarkup, KeyboardButton
from aiogram.utils import executor

# Настройка логирования
logging.basicConfig(level=logging.INFO)

# Токен бота (замените на свой)
API_TOKEN = '8556155744:AAGHmNLONQDCDlHuorTXdnYtSjJph3OesY8
'

# Инициализация бота и диспетчера
bot = Bot(token=API_TOKEN)
dp = Dispatcher(bot)

# Создаем клавиатуру с основными кнопками
main_keyboard = ReplyKeyboardMarkup(resize_keyboard=True)
main_keyboard.add(
    KeyboardButton("Яндекс Сплит💳"),
    KeyboardButton("Удаленные сообщения 🗑️"),
    KeyboardButton("Пробив человека 📊")
)

# Команда /start
@dp.message_handler(commands=['start', 'help'])
async def send_welcome(message: types.Message):
    await message.answer(
        "👋 Добро пожаловать!\n\n"
        "Выберите нужную функцию:",
        reply_markup=main_keyboard
    )

# Обработка нажатий на кнопки
@dp.message_handler(lambda message: message.text == "Яндекс Сплит💳")
async def process_yandex_split(message: types.Message):
    await message.answer(
        "💳 *Яндекс Сплит*\n\n"
        "Функция Яндекс Сплит будет реализована позже.\n\n"
        "Выберите другую функцию:",
        parse_mode="Markdown",
        reply_markup=main_keyboard
    )

@dp.message_handler(lambda message: message.text == "Удаленные сообщения 🗑️")
async def process_deleted_messages(message: types.Message):
    await message.answer(
        "🗑️ *Удаленные сообщения*\n\n"
        "Функция работы с удаленными сообщениями будет реализована позже.\n\n"
        "Выберите другую функцию:",
        parse_mode="Markdown",
        reply_markup=main_keyboard
    )

@dp.message_handler(lambda message: message.text == "Пробив человека 📊")
async def process_person_search(message: types.Message):
    await message.answer(
        "📊 *Пробив человека*\n\n"
        "Функция поиска информации будет реализована позже.\n\n"
        "Выберите другую функцию:",
        parse_mode="Markdown",
        reply_markup=main_keyboard
    )

# Обработка остальных сообщений
@dp.message_handler()
async def echo(message: types.Message):
    await message.answer(
        "Пожалуйста, используйте кнопки для навигации",
        reply_markup=main_keyboard
    )

# Запуск бота
if __name__ == '__main__':
    executor.start_polling(dp, skip_updates=True)