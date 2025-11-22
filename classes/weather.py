"""Клас Weather - погода локації"""

from settings import TOKEN_OWM
from utils import weather_icon, wind_duration

class Weather:
    """Клас Weather - погода локації"""
    def __init__(self, city, session):
        self.__city = city
        self.__session = session
        self.__url = (f"https://api.openweathermap.org/data/2.5/weather?"
                      f"q={self.__city}&appid={TOKEN_OWM}&units=metric&lang=ua")

    async def _get_data(self):
        """Отримати дані погоди локації з сервера сайту openweather"""
        async with self.__session.get(self.__url) as response:
            response.raise_for_status()
            return await response.json()

    async def get_text(self):
        """Отримати текст прогнозу погоди з потрібними даними і форматом"""
        data = await self._get_data()
        city = f"Місто <b>{self.__city}</b>"
        temperature = f"<b>{round(data["main"]["temp"])}°C</b>"
        desc = f"{weather_icon(data["weather"][0]["icon"])} {data["weather"][0]["description"]}"
        temperature_feel = f"Температура вдчуття <b>{round(data["main"]["feels_like"])}°C</b>"
        temperature_min = f"Мінімальна температура <b>{round(data["main"]["temp_min"])}°C</b>"
        temperature_max = f"Максимальна температура <b>{round(data["main"]["temp_max"])}°C</b>"
        pressure = f"Атмосферний тиск <b>{round(data["main"]["pressure"] / 1.3332)}мм.рт.ст</b>"
        humidity = f"Вологість <b>{data["main"]["humidity"]}%</b>"
        wind = (f"Швидкість вітру <b>{data["wind"]["speed"]}м/с</b>, "
                f"напрям руху <b>{wind_duration(data["wind"]["deg"])}</b>")
        result = (f"{city}\n{temperature} {desc}\n{temperature_feel}\n{temperature_min}\n"
                  f"{temperature_max}\n{pressure}\n{humidity}\n{wind}")
        return result
