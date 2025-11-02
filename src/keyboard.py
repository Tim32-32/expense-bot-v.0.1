from aiogram.types import KeyboardButton, ReplyKeyboardMarkup, InlineKeyboardMarkup, InlineKeyboardButton


main = ReplyKeyboardMarkup(keyboard=[
    [KeyboardButton(text='Мои расходы')],
    [KeyboardButton(text='Добавить расход'), KeyboardButton(text='Удалить расход')]
],
        resize_keyboard=True,
        input_field_placeholder='Выберети пункты меню',
)
