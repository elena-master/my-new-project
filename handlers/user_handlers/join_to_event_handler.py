from aiogram import Bot, types, Router, F
from aiogram.filters import Command
from aiogram.types import FSInputFile, InputMediaVideo
from aiogram.fsm.context import FSMContext

import logging
from config_data.config_data import Config, load_config
from keyboard import admin_keyboard, user_keyboard
from database.requests import admin_requests, user_requests



config: Config = load_config()
router = Router()

channel_id = str(config.tg_bot.group_id)[4:]

@router.message(F.text == '🎁 Участвовать в конкурсе')
async def join_to_event(message: types.Message):
    """
    Получение ссылки на конкурс
    :param message:
    :return:
    """
    logging.info('join_to_event')
    user_id = int(message.from_user.id)
    message_id = await user_requests.get_event_message_id()
    if message_id:
        check = await user_requests.check_only_user_in_contest(user_id)
        if not check:
            url = f'https://t.me/c/{channel_id}/{message_id}'
            markup = await user_keyboard.join_to_event_button(url)
            video = await user_requests.get_videos('hello')
            text = ('Привет, это Herbal Harbour 💚\n'
                    'Мы создали этот конкурс с одной целью — дать максимальную пользу от продуктов Herbal Harbour. Мы надеемся, что это сделает тебя самой красивой и здоровой. А мы в этом поможем 🤗\n\n'
                    'Нажми на кнопку, чтобы перейти к посту с конкурсом 👇')
            await message.answer_video(video=video,
                                       caption=text,
                                       reply_markup=markup)

        else:
            video = await user_requests.get_videos('end')
            text = (f'Ты уже участвуешь в конкурсе 💚 \n'
                    f'Победителей объявим {check} в нашем Telegram-канале — не пропусти этот момент💫 Оставайся с нами 🌿')
            await message.answer_video(video=video,
                                       caption=text)

    else:
        video = await user_requests.get_videos('steps')
        text = ('Сейчас активных конкурсов нет, но они обязательно появятся в ближайшее время 💚\n\n'
                '✨ Следи за новостями в нашем телеграм канале, чтобы не пропустить это событие ✨')
        await message.answer_video(video=video,
                                   caption=text)