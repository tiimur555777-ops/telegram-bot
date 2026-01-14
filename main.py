import asyncio
from aiogram import Bot, Dispatcher, F
from aiogram.types import Message, InlineKeyboardMarkup, InlineKeyboardButton
from aiogram.filters import CommandStart
from aiogram.client.default import DefaultBotProperties

# ======================
# НАСТРОЙКИ
# ======================

BOT_TOKEN = "8425321222:AAGhhQ-Dd5dZ4nf9EF9cdGJJFgaZcWqkzAc"

# ======================
# ТЕКСТЫ
# ======================

WELCOME_TEXT = (
    "Вас вітає <b>Рекрутингова агенція GLOBAL CAPITAL🇺🇦</b>\n\n"
    "Ми допоможемо вам із працевлаштуванням у таких містах України як:\n\n"
    "🔼 <b>Дніпро</b>, менеджер Аріна @arinakirichhr\n"
    "🔼 <b>Хмельницький</b>, менеджер Анастасія @nastyahrkhm\n"
    "🔼 <b>Київ</b>, менеджер Анна @hrddirector\n"
    "🔼 <b>Черкаси</b>, менеджер Анастасія @murmauuuuuuuu\n\n"
    "Також якщо ви розглядаєте переїзд у будь-яке з цих міст — "
    "допоможемо знайти вам роботу з <b>безкоштовним житлом!🏠</b>\n\n"
    "✍️ Напишіть нам:\n"
    "<b>\"Шукаю роботу (місто)\"</b>\n"
    "та ми підберемо для вас найкращу вакансію!🫂"
)

CITY_TEXT = "Оберіть місто, в якому плануєте працювати"

# ======================
# КНОПКИ
# ======================

city_keyboard = InlineKeyboardMarkup(
    inline_keyboard=[
        [InlineKeyboardButton(text="Дніпро", url="https://t.me/arinakirichhr")],
        [InlineKeyboardButton(text="Хмельницький", url="https://t.me/nastyahrkhm")],
        [InlineKeyboardButton(text="Київ", url="https://t.me/hrddirector")],
        [InlineKeyboardButton(text="Черкаси", url="https://t.me/murmauuuuuuuu")]
    ]
)

# ======================
# БОТ
# ======================

bot = Bot(
    token=BOT_TOKEN,
    default=DefaultBotProperties(parse_mode="HTML")
)

dp = Dispatcher()

# Команда /start
@dp.message(CommandStart())
async def start(message: Message):
    await message.answer(WELCOME_TEXT)

# Любое сообщение от пользователя
@dp.message(F.text)
async def any_text(message: Message):
    await message.answer(CITY_TEXT, reply_markup=city_keyboard)

# ======================
# ЗАПУСК
# ======================

async def main():
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())
