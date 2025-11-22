"""Створення кнопок """

from aiogram.types import KeyboardButton, ReplyKeyboardRemove
from aiogram.utils.keyboard import ReplyKeyboardBuilder

#main_menu
main_menu = ReplyKeyboardBuilder()
main_menu.add(KeyboardButton(text="моє місцезнаходження", request_location=True))
main_menu.add(KeyboardButton(text="мої локації"))
main_menu.add(KeyboardButton(text="змінити локації"))
main_menu.adjust(1)

#action_menu
action_menu = ReplyKeyboardBuilder()
action_menu.add(KeyboardButton(text="додати"))
action_menu.add(KeyboardButton(text="видалити"))
action_menu.add(KeyboardButton(text="назад"))
action_menu.adjust(2, 1)

#confirm_menu
confirm_menu = ReplyKeyboardBuilder()
confirm_menu.add(KeyboardButton(text="так"))
confirm_menu.add(KeyboardButton(text="ні"))
confirm_menu.adjust(2)

#back_menu
back_menu = ReplyKeyboardBuilder()
back_menu.add(KeyboardButton(text="назад"))

#delete menu
del_btns = ReplyKeyboardRemove()
