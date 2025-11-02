from aiogram import Router, types
from aiogram.filters import CommandStart
from aiogram.types import Message
from aiogram.fsm.context import FSMContext
from aiogram.fsm.state import State, StatesGroup

from src.keyboard import main
from src.services import add_expense, get_expenses

router = Router()

class ExpenseAdd(StatesGroup):
    waiting_for_amount = State()
    waiting_for_category = State()
    waiting_for_description = State()

@router.message(CommandStart())
async def cmd_start(message: Message):
    await message.answer('Добро пожаловать в Expense Bot!', reply_markup=main)

@router.message(lambda m: m.text == "Добавить расход")
async def start_add_expense(message: Message, state: FSMContext):
    await message.answer("Введите сумму расхода:")
    await state.set_state(ExpenseAdd.waiting_for_amount)

@router.message(ExpenseAdd.waiting_for_amount)
async def process_amount(message: Message, state: FSMContext):
    try:
        amount = float(message.text)
    except ValueError:
        await message.answer("Пожалуйста, введите число.")
        return
    await state.update_data(amount=amount)
    await message.answer("Введите категорию расхода:")
    await state.set_state(ExpenseAdd.waiting_for_category)

@router.message(ExpenseAdd.waiting_for_category)
async def process_category(message: Message, state: FSMContext):
    await state.update_data(category=message.text)
    await message.answer("Введите описание расхода (можно пропустить или написать '-'):")
    await state.set_state(ExpenseAdd.waiting_for_description)

@router.message(ExpenseAdd.waiting_for_description)
async def process_description(message: Message, state: FSMContext):
    data = await state.get_data()
    amount = data["amount"]
    category = data["category"]
    description = message.text if message.text != '-' else None

    res = await add_expense(amount, category, description)
    # Можно красиво отобразить результат:
    if isinstance(res, dict):
        msg = f"Запись добавлена:\nКатегория: {res.get('category')}\nСумма: {res.get('amount')}\nОписание: {res.get('description')}\nДата: {res.get('date')}"
    else:
        msg = f"Ошибка: {res}"
    await message.answer(msg)
    await state.clear()

@router.message(lambda m: m.text == "Мои расходы")
async def show_expenses(message: Message):
    res = await get_expenses()
    if not isinstance(res, list) or not res:
        await message.answer("Расходов нет.")
        return

    # Красивый список всех расходов
    expenses_text = ""
    for x in res:
        expenses_text += (
            f"#{x.get('id')} | {x.get('date', '')}\n"
            f"Категория: {x.get('category', '')}\n"
            f"Сумма: {x.get('amount', '')}\n"
            f"Описание: {x.get('description', '')}\n\n"
        )
    await message.answer(expenses_text)
