"""Клас City - дані по локації"""

from settings import TOKEN_OWM

class City:
    """Клас City - дані по локації"""
    def __init__(self, location, session):
        self.__location = location
        self.__session = session
        self.__url = ""

    async def __get_data(self):
        """Отримати дані локації з сервера сайту openweathermap.org по координатах"""
        self.__url = (f"https://api.openweathermap.org/geo/1.0/reverse?lat="
                      f"{self.__location.latitude}&lon={self.__location.longitude}&"
                      f"limit=5&appid={TOKEN_OWM}&lang=ua")
        async with self.__session.get(self.__url) as response:
            response.raise_for_status()
            return await response.json()

    async def get_text(self):
        """Отримати назву локації"""
        data = await self.__get_data()
        return data[0]["local_names"]["uk"]
