"""Головний файл програми"""
import asyncio

from aiogram import Bot, Dispatcher, types, F
from aiogram.filters import CommandStart, Command
from aiogram.enums import ParseMode
from aiogram.types import BotCommandScopeAllPrivateChats
import aiohttp

from settings import TOKEN_TG
from commands import private
from classes.weather import Weather
from classes.city import City
from classes.nvg import Nvg
from classes.location_menu import LocationMenu
from buttons import del_btns, main_menu, action_menu, confirm_menu, back_menu

bot = Bot(TOKEN_TG)
dp = Dispatcher()

dp.message.filter()
nvg = Nvg()
location_menu = LocationMenu()

@dp.message(CommandStart())
async def start(message: types.Message):
    """команда start"""
    nvg.menu = "main"
    await location_menu.get_menu(message.from_user.id) # список міст користувача
    await message.answer("старт",
                         reply_markup=main_menu.as_markup(
                             resize_keyboard=True,
                             input_field_placeholder="введіть назву міста"
                         ))

@dp.message(F.text.lower() == "about")
@dp.message(Command("about"))
async def about(message: types.Message):
    """команда about або текст about"""
    text = ("Бот PyAssentWeather показує погоду на теперішній час по заданому місту."
            "Використовуються дані з сайту https://openweathermap.org/")
    await message.answer(text, reply_markup=del_btns)

@dp.message(F.text.lower() == "мої локації")
async def list_locations(message: types.Message):
    """кнопка або текст мої локації"""
    nvg.action = ""
    # список локацій
    await message.answer("мої локації", parse_mode=ParseMode.HTML,
                                reply_markup=location_menu.items.as_markup(
                                resize_keyboard=True,
                                input_field_placeholder="введіть назву міста"
                            ))

@dp.message(F.text.lower() == "змінити локації")
async def change_locations(message: types.Message):
    """кнопка або текст змінити локації"""
    nvg.menu = "action"
    await message.answer("змінити локації", parse_mode=ParseMode.HTML,
                                reply_markup=action_menu.as_markup(
                                resize_keyboard=True,
                                input_field_placeholder="виберіть дію"
                            ))

@dp.message(F.text.lower() == "додати")
async def add_locations(message: types.Message):
    """кнопка або текст додати"""
    nvg.action = "add_location"
    nvg.menu = "back"
    await message.answer("додавання локації", parse_mode=ParseMode.HTML,
                         reply_markup=back_menu.as_markup(
                             resize_keyboard=True,
                             input_field_placeholder="виберіть дію"
                         ))

@dp.message(F.text.lower() == "видалити")
async def delete_locations(message: types.Message):
    """кнопка або текст видалити"""
    nvg.action = "delete_location"
    nvg.menu = "location"
    await message.answer("видалення локації",
                                reply_markup=location_menu.items.as_markup(
                                resize_keyboard=True,
                                input_field_placeholder="виберіть місто"
                            ))

@dp.message(F.text.lower() == "ні")
async def no_del_locations(message: types.Message):
    """кнопка або текст ні"""
    nvg.action = ""
    nvg.menu = "action"
    await message.answer("видалення локації",
                                reply_markup=action_menu.as_markup(
                                resize_keyboard=True,
                                input_field_placeholder="виберіть місто"
                            ))

@dp.message(F.text.lower() == "так")
async def yes_del_locations(message: types.Message):
    """кнопка або текст так"""
    nvg.action = ""
    nvg.menu = "action"
    try:
        nvg.menu = "action"
        # видалити кнопку з назвою локації (id користувача та назва лкації)
        await location_menu.delete_city(message.from_user.id, nvg.delete_city)
        nvg.delete_city = ""
        await message.answer("видалення локації",
                                    reply_markup=action_menu.as_markup(
                                    resize_keyboard=True,
                                    input_field_placeholder="виберіть місто"
                                ))
    except Exception as e:
        nvg.menu = "main"
        await message.answer("помилка видалення!",
                             reply_markup=main_menu.as_markup(
                                 resize_keyboard=True,
                                 input_field_placeholder="введіть назву міста"
                             ))

@dp.message(F.text.lower() == "назад")
async def back(message: types.Message):
    """кнопка або текст назад"""
    if (nvg.menu == "location" and nvg.action == "delete_location" or
            nvg.menu == "back" and nvg.action == "add_location" or
            nvg.menu == "confirm"):
        nvg.action = ""
        nvg.menu = "action"
        await message.answer("виберіть дію",
                             reply_markup=action_menu.as_markup(
                                 resize_keyboard=True,
                                 input_field_placeholder="виберіть дію"
                             ))
    elif (nvg.menu in ("main", "action", "") or
        nvg.menu == "location" and nvg.action == ""):
        nvg.menu = "main"
        await message.answer("виберіть дію",
                             reply_markup=main_menu.as_markup(
                                 resize_keyboard=True,
                                 input_field_placeholder="виберіть дію"
                             ))

@dp.message(F.location)
async def get_location(message: types.Message):
    """кнопка моє місцезнаходження"""
    nvg.menu = "location"
    try:
        async with aiohttp.ClientSession() as session:
            # отримати дані по місту (координати локації та сесія)
            city = City(message.location, session)
            # назва локації
            data_city = await city.get_text()
            # чи існує локація в списку
            is_exist = location_menu.is_exist(data_city.title())
            # локація існує в списку
            if is_exist:
                await message.answer(f"місто {data_city.title()} вже існує у списку",
                                     reply_markup=main_menu.as_markup(
                                         resize_keyboard=True,
                                         input_field_placeholder="введіть назву міста"
                                     ))
            # локація не існує в списку
            else:
                # отримати погоду за містом (назва локації та сесія)
                weather = Weather(data_city.title(), session)
                data = await weather.get_text()
                # додати локацію до БД та списку
                await location_menu.add_city(message.from_user.id, data_city.title())
                await message.answer(f"місто {data_city.title()} додано до списку",
                                     reply_markup=main_menu.as_markup(
                                         resize_keyboard=True,
                                         input_field_placeholder="введіть назву міста"
                                     ))
                await message.answer(data, parse_mode=ParseMode.HTML)
    except aiohttp.ClientError as e:
        # локації не існує на сервері
        await message.answer(f"міста {data_city.title()} не існує",
                             reply_markup=main_menu.as_markup(
                                 resize_keyboard=True,
                                 input_field_placeholder="введіть назву міста"
                             ))
    except Exception as e:
        # системна помилка
        nvg.menu = "main"
        await message.answer("помилка додавання!",
                             reply_markup=main_menu.as_markup(
                                 resize_keyboard=True,
                                 input_field_placeholder="введіть назву міста"
                             ))

@dp.message(F.text)
async def weather_data(message: types.Message):
    """Будь-який текст. Дії: додавання, вижалення локації, отримання даних погоди по локації"""
    if nvg.action == "add_location":
        # додавання локації до списку
        nvg.action = ""
        nvg.menu = "action"
        is_exist = location_menu.is_exist(message.text.title())  # чи існує вже у списку
        if is_exist:
            await message.answer(f"місто {message.text.title()} вже існує у списку",
                                 reply_markup=action_menu.as_markup(
                                     resize_keyboard=True,
                                     input_field_placeholder="введіть назву міста"
                                 ))
        else:
            async with aiohttp.ClientSession() as session:
                try:
                    # отримання даних погоди у локації
                    weather = Weather(message.text.title(), session)
                    await weather.get_text()
                    # додавання локації до списку
                    await location_menu.add_city(message.from_user.id, message.text.title())
                    await message.answer(f"місто {message.text.title()} додано до списку",
                                         reply_markup=action_menu.as_markup(
                                             resize_keyboard=True,
                                             input_field_placeholder="введіть назву міста"
                                         ))
                except aiohttp.ClientError as e:
                    # локаціїї не існує на сервері
                    await message.answer(f"міста {message.text.title()} не існує",
                                         reply_markup=action_menu.as_markup(
                                             resize_keyboard=True,
                                             input_field_placeholder="введіть назву міста"
                                         ))
                except Exception as e:
                    # системна помилка
                    nvg.menu = "main"
                    await message.answer("помилка додавання!",
                                         reply_markup=main_menu.as_markup(
                                             resize_keyboard=True,
                                             input_field_placeholder="введіть назву міста"
                                         ))
    elif nvg.action == "delete_location":
        # видалення локації зі списку
        nvg.menu = "confirm" # меню підтвердження видалення
        is_exist = location_menu.is_exist(message.text.title()) # чи існує вже у списку
        if is_exist:
            try:
                nvg.delete_city = message.text.title() # зберегти назву локації для видалення
                nvg.action = "delete_location"
                await message.answer(f"видалити {message.text.title()}?", parse_mode=ParseMode.HTML,
                                 reply_markup=confirm_menu.as_markup(
                                     resize_keyboard=True,
                                     input_field_placeholder="введіть назву міста"
                                 ))
            except Exception as e:
                    # системна помилка
                    nvg.menu = "main"
                    await message.answer("помилка видалення!",
                                         reply_markup=main_menu.as_markup(
                                             resize_keyboard=True,
                                             input_field_placeholder="введіть назву міста"
                                         ))
        else:
            nvg.action = ""
            await message.answer(f"міста {message.text.title()} немає у списку локацій",
                                 reply_markup=confirm_menu.items.as_markup(
                                     resize_keyboard=True,
                                     input_field_placeholder="виберіть місто"
                                 ))
    else:
        # інші дії (напр. назва міста)
        nvg.action = ""
        nvg.menu = ""
        async with aiohttp.ClientSession() as session:
            try:
                # отримати погоду по локації
                weather = Weather(message.text.title(), session)
                data = await weather.get_text()
                await message.answer(data, parse_mode=ParseMode.HTML)
            except aiohttp.ClientError as e:
                # не існує локації на сервері
                await message.reply(f"міста {message.text.title()} не існує")
            except Exception as e:
                # системна помилка
                nvg.menu = "main"
                await message.answer("помилка отримання даних!",
                                     reply_markup=main_menu.as_markup(
                                         resize_keyboard=True,
                                         input_field_placeholder="введіть назву міста"
                                     ))


async def main():
    """Запуск програми"""
    await bot.delete_webhook(drop_pending_updates=True)
    await bot.set_my_commands(commands=private, scope=BotCommandScopeAllPrivateChats())
    await dp.start_polling(bot)

asyncio.run(main())
