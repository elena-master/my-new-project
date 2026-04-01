from aiogram import Bot, types, Router, F
from aiogram.fsm.context import FSMContext
from aiogram.fsm.state import State, StatesGroup
from aiogram.filters import StateFilter, or_f
from aiogram.types import InputMediaPhoto, InputMediaVideo

import logging
from config_data.config_data import Config, load_config
from keyboard import admin_keyboard, user_keyboard
from database.requests import admin_requests, user_requests
from filters.admin_filter import IsSuperAdmin


config: Config = load_config()
router = Router()
router.message.filter(IsSuperAdmin())

class FsmNewsletter(StatesGroup):
    media = State()
    text = State()


@router.message(F.text == 'Создать рассылку 📄')
async def create_newslatter(message: types.Message, state: FSMContext):
    """
    Создание рассылки
    :param message:
    :param state:
    :return:
    """
    logging.info('create_newslatter')
    markup = await admin_keyboard.newslatter_keyboard()
    await state.clear()
    await message.answer('Выберите тип рассылки', reply_markup=markup)


@router.callback_query(F.data == 'back-to-select-type')
async def back_to_select_type(callback: types.CallbackQuery):
    """
    Возврат к выбору типа рассылки
    :param callback:
    :return:
    """
    logging.info('back_to_select_type')
    markup = await admin_keyboard.newslatter_keyboard()
    await callback.message.edit_text('Выберите тип рассылки', reply_markup=markup)


@router.callback_query(F.data == 'newslatter-type_select')
async def newslatter_all_users(callback: types.CallbackQuery, state: FSMContext):
    """
    Рассылка для всех пользователей
    :param callback:
    :param state:
    :return:
    """
    logging.info('newslatter_all_users')
    data = await admin_requests.get_all_contests()
    markup = await admin_keyboard.newslatter_type(data)
    await callback.message.edit_text('Выберите конкурс участникам которого хотите отправить рассылку',
                                     reply_markup=markup)


@router.callback_query(F.data.startswith('sel-typ_'))
async def select_type(callback: types.CallbackQuery, state: FSMContext):
    """
    Получение категории рассылки
    :param callback:
    :param state:
    :return:
    """
    logging.info('select_type')
    type = str(callback.data).split('_')[1]
    markup = await admin_keyboard.back_button_redact('back-to-select-type')
    await state.update_data(type=type)
    await state.set_state(FsmNewsletter.text)
    await callback.message.edit_text('Введите текст для рассылки 📄', reply_markup=markup)


@router.message(StateFilter(FsmNewsletter.text))
async def get_text(message: types.Message, state: FSMContext):
    """
    получение текста для рассылки
    :param message:
    :param state:
    :return:
    """
    logging.info('get_text')
    text = str(message.text)

    state_data = await state.get_data()
    markup = await admin_keyboard.media_buttons_newslatter(f'sel-typ_{state_data["type"]}')

    await state.update_data(text=text)
    await state.update_data(media='')
    await state.set_state(FsmNewsletter.media)
    await message.answer('Можете добавить фото/видео ', reply_markup=markup)


@router.message(StateFilter(FsmNewsletter.media))
async def get_media(message: types.Message, state: FSMContext):
    """
    Получение медиа файлов
    :param message:
    :param state:
    :return:
    """
    logging.info('get_media')
    state_data = await state.get_data()
    media = state_data['media']

    if message.video:
        file_id = f'video:{message.video.file_id}|'
        media += file_id

        await state.update_data(media=media)
        if len(media.split('|')) == 2:
            markup = await admin_keyboard.confirm_photo()
            await message.answer('✅ Медиафайлы добавлены, нажмите на кнопку чтобы продолжить', reply_markup=markup)

    elif message.photo:
        file_id = f'photo:{message.photo[-1].file_id}|'
        media += file_id

        await state.update_data(media=media)
        if len(media.split('|')) == 2:
            markup = await admin_keyboard.confirm_photo()
            await message.answer('✅ Медиафайлы добавлены, нажмите на кнопку чтобы продолжить', reply_markup=markup)

    else:
        await message.answer('Вы отправили не фото/видео, попробуйте еще раз')


@router.callback_query(or_f(F.data == 'scip-photos-newslatter', F.data == 'confirm-photo-newslatter'))
async def get_text(callback: types.CallbackQuery, state: FSMContext):
    """
    Получение текста для рассылки и вывод рассылки
    :param callback:
    :param state:
    :return:
    """
    logging.info('get_text')
    state_data = await state.get_data()
    media = state_data['media']
    message_text = state_data['text']

    media_list = []
    media_input = media.split('|')[:-1]
    if media_input:
        for elem in media_input:
            if media_input.index(elem) != 0:
                if elem.split(':')[0] == 'photo':
                    photo = InputMediaPhoto(media=elem.split(':')[1])
                    media_list.append(photo)
                else:
                    video = InputMediaVideo(media=elem.split(':')[1])
                    media_list.append(video)
            else:
                if elem.split(':')[0] == 'photo':
                    photo = InputMediaPhoto(media=elem.split(':')[1], caption=message_text)
                    media_list.append(photo)
                else:
                    video = InputMediaVideo(media=elem.split(':')[1], caption=message_text)
                    media_list.append(video)

        markup = await admin_keyboard.newslatter_buttons()
        await callback.message.delete()
        await callback.message.answer_media_group(media=media_list)
        await callback.message.answer('Нажмите на кнопку чтобы отправить рассылку, либо отменить отправку',
                                      reply_markup=markup)

    else:
        markup = await admin_keyboard.newslatter_buttons()
        await callback.message.edit_text(message_text, reply_markup=markup)


@router.callback_query(F.data.startswith('send-button_'))
async def send_or_no(callback: types.CallbackQuery, state: FSMContext, bot: Bot):
    """
    Отправить рассылку или нет
    :param callback:
    :param state:
    :param bot:
    :return:
    """
    logging.info('send_or_no')
    flag = str(callback.data).split('_')[1]
    if flag == 'yes':
        state_data = await state.get_data()
        users = state_data['type']
        media = state_data['media']
        text = state_data['text']

        user_ids = await admin_requests.select_ids_to_newslatter(users)
        cnt_users = len(user_ids)

        media_list = []
        media_input = media.split('|')[:-1]
        if media_input:
            for elem in media_input:
                if media_input.index(elem) != 0:
                    if elem.split(':')[0] == 'photo':
                        photo = InputMediaPhoto(media=elem.split(':')[1])
                        media_list.append(photo)
                    else:
                        video = InputMediaVideo(media=elem.split(':')[1])
                        media_list.append(video)
                else:
                    if elem.split(':')[0] == 'photo':
                        photo = InputMediaPhoto(media=elem.split(':')[1], caption=text)
                        media_list.append(photo)
                    else:
                        video = InputMediaVideo(media=elem.split(':')[1], caption=text)
                        media_list.append(video)

            cnt_false = 0
            for id in user_ids:
                try:
                    await bot.send_media_group(chat_id=id, media=media_list)
                except:
                    cnt_false += 1
                    pass

        else:
            cnt_false = 0
            for id in user_ids:
                try:
                    await bot.send_message(chat_id=id, text=text)
                except:
                    cnt_false += 1
                    pass

        await callback.message.edit_text(f'✅ Рассылка отправлена на {cnt_users} пользователей\n\n'
                                         f'Получили: {cnt_users - cnt_false}/{cnt_users} пользователей')
        await state.clear()

    else:
        await callback.message.edit_text('Отправка рассылки отменена ❌')












