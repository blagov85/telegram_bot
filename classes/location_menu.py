"""Клас LocationMenu - динамічне меню з збереженими локаціями"""

import aiosqlite
from aiogram.utils.keyboard import ReplyKeyboardBuilder
from aiogram.types import KeyboardButton

class LocationMenu:
    """Клас LocationMenu - динамічне меню з збереженими локаціями"""
    def __init__(self):
        self.items = ReplyKeyboardBuilder()

    async def get_menu(self, user_id: int):
        """Отримати меню з локаціями з БД"""
        loc_menu = ReplyKeyboardBuilder()
        cities = await self.__get_cities_db(user_id)
        for city in cities:
            loc_menu.add(KeyboardButton(text=city[0]))
        loc_menu.add(KeyboardButton(text="назад"))
        loc_menu.adjust(1)
        self.items = loc_menu

    async def add_city(self, user_id: int, city: str):
        """Додати локацію до меню і БД"""
        await self.__add_city_db(user_id, city)
        loc_menu = ReplyKeyboardBuilder()
        cities = await self.__get_cities_db(user_id)
        for city_ in cities:
            loc_menu.add(KeyboardButton(text=city_[0]))
        loc_menu.add(KeyboardButton(text="назад"))
        loc_menu.adjust(1)
        self.items = loc_menu

    async def delete_city(self, user_id: int, city: str):
        """Видалити локацію з меню та БД"""
        await self.__delete_city_db(user_id, city)
        loc_menu = ReplyKeyboardBuilder()
        cities = await self.__get_cities_db(user_id)
        for city_ in cities:
            loc_menu.add(KeyboardButton(text=city_[0]))
        loc_menu.add(KeyboardButton(text="назад"))
        loc_menu.adjust(1)
        self.items = loc_menu

    async def __get_cities_db(self, user_id: int):
        """Отримати список локацій з БД"""
        async with aiosqlite.connect('weather.db') as db:
            async with db.execute("SELECT city FROM cities WHERE user_id = ? "
                                  "ORDER BY id DESC", (user_id,)) as cursor:
                user_data = await cursor.fetchall()
                return user_data

    async def __add_city_db(self, user_id: int, city: str):
        """Додати локацію до БД"""
        async with aiosqlite.connect('weather.db') as db:
            await db.execute("INSERT INTO cities (user_id, city) VALUES (?, ?)", (user_id, city))
            await db.commit()

    async def __delete_city_db(self, user_id: int, city: str):
        """Видалити локацію з БД"""
        async with aiosqlite.connect('weather.db') as db:
            await db.execute("DELETE FROM cities WHERE user_id = ? AND city = ?", (user_id, city))
            await db.commit()

    def is_exist(self, city):
        """Перевірка існування локації в location_menu"""
        for row in self.items.buttons:
            if row.text == "назад":
                continue
            if city.title() == row.text.title():
                return True
        return False
