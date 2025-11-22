"""
    Клас Nvg - Навігатор бота - визначає
    поточний стан дій, меню, локуцію, що видаляється
"""
class Nvg:
    """
        Клас Nvg - Навігатор бота - визначає
        поточний стан дій, меню, локуцію, що видаляється
    """
    def __init__(self):
        self.__menu = "main"
        self.__action = ""
        self.__delete_city = ""

    @property
    def menu(self):
        """Отримати поточне меню"""
        return self.__menu

    @menu.setter
    def menu(self, menu):
        """Записати поточне меню"""
        self.__menu = menu

    @property
    def action(self):
        """Отримати поточну дію"""
        return self.__action

    @action.setter
    def action(self, action):
        """Записати поточну дію"""
        self.__action = action

    @property
    def delete_city(self):
        """Отримати локацію, що видаляється"""
        return self.__delete_city

    @delete_city.setter
    def delete_city(self, delete_city):
        """Записати локацію, що видаляється"""
        self.__delete_city = delete_city
