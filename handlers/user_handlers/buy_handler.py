from aiogram import Bot, types, Router, F
from aiogram.fsm.context import FSMContext
from aiogram.fsm.state import default_state, StatesGroup, State
from aiogram.filters import StateFilter

import logging
from config_data.config_data import Config, load_config
from keyboard import admin_keyboard, user_keyboard
from database.requests import admin_requests, user_requests


config: Config = load_config()
router = Router()


badds_dict = {'calogen-hondro': 'Коллаген хондро',
              'colagen-marm': "Коллаген в виде мармелада",
              'multi-badd': "Мультивитамин мармелад",
              'omega': 'Омега-3',
              'magniy-b6': 'Магний-b6',
              'cink': 'Цинк',
              'iron': "Железо C",
              '5-htp': '5-htp'
              }


class FsmTime(StatesGroup):
    get_time = State()


@router.message(F.text == '🛒 Купить')
async def buy(message: types.Message, state: FSMContext):
    """
    Кнопка купить
    :param message:
    :param state:
    :return:
    """
    logging.info('buy')
    text = ('🛒 Каталог продукции Herbal Harbour 💚\n\n'
            'Выберите продукт для получения подробной информации:')
    markup = await user_keyboard.badd_buttons(True)
    await state.clear()
    await message.answer(text, reply_markup=markup)


@router.callback_query(F.data == 'back-to-budds_buy')
async def back_to_budds(callback: types.CallbackQuery, bot: Bot):
    """
    Возврат к списку товаров
    :param callback:
    :param bot:
    :return:
    """
    logging.info('back_to_budds')
    text = ('🛒 Каталог продукции Herbal Harbour 💚\n\n'
            'Выберите продукт для получения подробной информации:')
    markup = await user_keyboard.badd_buttons(True)
    await callback.message.delete()
    await callback.message.answer(text, reply_markup=markup)


@router.callback_query(F.data.startswith('buy-badd_'))
async def select_budd(callback: types.CallbackQuery):
    """
    Выбор бадда
    :param callback:
    :return:
    """
    logging.info('select_budd')
    user_id = int(callback.from_user.id)
    badd_name = str(callback.data).split('_')[1]

    check = await user_requests.check_notify(user_id, badds_dict[badd_name])
    markup = await user_keyboard.buy_badd(badd_name, check)
    photo, caption = await user_requests.get_badd_photo(badd_name)

    await callback.message.delete()
    await callback.message.answer_photo(photo=photo, reply_markup=markup, caption=caption)

















