from aiogram import Bot, types, Router, F
from aiogram.fsm.context import FSMContext

import logging
from config_data.config_data import Config, load_config
from keyboard import admin_keyboard, user_keyboard
from database.requests import admin_requests, user_requests


config: Config = load_config()
router = Router()


@router.message(F.text == '📞 Служба заботы')
async def health_service(message: types.Message, state: FSMContext):
    """
    Служба заботы
    :param message:
    :param state:
    :return:
    """
    logging.info('health_service')
    text = ('📞 Служба заботы Herbal Harbour\n\n'
            'Мы всегда готовы помочь вам! Нажмите на кнопку чтобы связаться с нами')

    markup = await user_keyboard.health_service()
    await state.clear()
    await message.answer(text, reply_markup=markup)