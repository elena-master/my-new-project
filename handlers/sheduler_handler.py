from datetime import datetime

from aiogram import Bot, types, Router, F
from aiogram.types import InputMediaPhoto, InputMediaVideo

import logging
from database.requests import sheduler_requests
from keyboard import sheduler_buttons
from config_data.config_data import Config, load_config

router = Router()
config: Config = load_config()


async def notify_func(bot: Bot):
    """
    Функция напоминалака
    :param bot:
    :return:
    """
    time = datetime.now().strftime("%H:%M")
    logging.info(f'Напоминание: {time}')

    data = await sheduler_requests.select_notify(time)
    for elem in data:
        elem = elem.__dict__
        text = (f'⏰ Время принимать ваши витамины!\n\n'
                f'💊 {elem["badd_name"]}')

        try:
            await bot.send_message(chat_id=elem['user_id'], text=text)
        except Exception as e:
            print(e)
            pass


async def contest_func(bot: Bot):
    """
    функция публикации поста
    :param bot:
    :return:
    """
    logging.info('contest_function')
    date = datetime.now().strftime("%d.%m.%Y %H:%M")
    contest = await sheduler_requests.contest_to_post(date)

    message_id = None

    if contest:
        text = (f'{contest["short_name"]}\n\n'
                f'{contest["main_text"]}\n\n'
                f'# Кол-во победителей: {contest["winners_cnt"]}')
        markup = await sheduler_buttons.post_button(contest["button_text"], f'https://t.me/{config.tg_bot.bot_name_for_link}?start=contest_{contest["id"]}')

        media_list = []
        media = None
        if contest['media']:
            media = contest['media'].split('|')
            print(media)
            for elem in media[:-1]:
                split_elem = elem.split(':')
                print(split_elem)
                if split_elem[0] == 'photo':
                    photo = InputMediaPhoto(media=split_elem[1])
                    media_list.append(photo)
                else:
                    video = InputMediaVideo(media=split_elem[1])
                    media_list.append(video)

        send_post = None
        if len(media_list) > 1:
            send_post = await bot.send_media_group(chat_id=config.tg_bot.group_id,media=media_list)
            await bot.send_message(chat_id=config.tg_bot.group_id, text=text, reply_markup=markup)
        elif len(media_list) == 0:
            send_post = await bot.send_message(chat_id=config.tg_bot.group_id, text=text, reply_markup=markup)
        else:
            if isinstance(media_list[0], InputMediaPhoto):
                send_post = await bot.send_photo(chat_id=config.tg_bot.group_id,photo=media[0].split(':')[1], caption=text,
                                                    reply_markup=markup)
            else:
                send_post = await bot.send_video(chat_id=config.tg_bot.group_id, video=media[0].split(':')[1], caption=text,
                                                    reply_markup=markup)

        message_id = send_post.message_id
        contest_id = contest['id']
        await sheduler_requests.update_message_id(message_id, contest_id)


async def end_of_contest(bot: Bot):
    """
    Подведение итогов конкурса
    :param bot:
    :return:
    """
    logging.info('end_of_contest')
    date = datetime.now().strftime("%d.%m.%Y %H:%M")
    print(date)
    contest, winners = await sheduler_requests.select_contest_to_end(date)
    if contest:
        text_end = (f'{contest["short_name"]}\n\n'
                    f'{contest["end_text"]}\n\n'
                    f'Победители:\n')

        for username in winners:
            text_end += f'{winners.index(username) + 1} @{username}\n'

        await bot.send_message(chat_id=config.tg_bot.group_id, text=text_end)





















