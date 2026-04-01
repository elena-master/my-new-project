from aiogram import Bot, types, Router, F
from aiogram.fsm.context import FSMContext
from aiogram.types import InputMediaPhoto, InputMediaVideo
from aiogram.filters import Command

import logging
from config_data.config_data import Config, load_config
from keyboard import admin_keyboard, user_keyboard
from database.requests import admin_requests, user_requests
from filters.admin_filter import IsSuperAdmin


config: Config = load_config()
router = Router()
router.message.filter(IsSuperAdmin())


@router.message(F.text == 'Мои конкурсы 📋')
async def my_contests(message: types.Message, state: FSMContext):
    """
    Вывод конкурсов
    :param message:
    :param state:
    :return:
    """
    logging.info('my_contests')
    await state.clear()
    data = await admin_requests.get_all_contests()
    if data:
        markup = await admin_keyboard.select_contest_type()
        await message.answer('Выберите тип конкурса', reply_markup=markup)
    else:
        await message.answer('❌ У вас еще нет созданных конкурсов')


@router.callback_query(F.data == 'back-to-select-type')
async def back_to_get_type(callback: types.CallbackQuery):
    """
    Назад к выбору типа конктеста
    :param callback:
    :return:
    """
    logging.info('back_to_get_type')
    markup = await admin_keyboard.select_contest_type()
    await callback.message.edit_text('Выберите тип конкурса', reply_markup=markup)


@router.callback_query(F.data.startswith('select-type-contest_'))
async def select_type_of_contest(callback: types.CallbackQuery, state: FSMContext):
    """
    Выбор типа конкурса
    :param callback:
    :param state:
    :return:
    """
    logging.info('select_type_of_contest')
    type_ = str(callback.data).split('_')[1]
    await state.update_data(type=type_)
    data = await admin_requests.get_contest_by_filter(type_)
    if data:
        markup = await admin_keyboard.contests_buttons(data, 0)
        await callback.message.edit_text('Выберите конкурс', reply_markup=markup)
    else:
        markup = await admin_keyboard.select_contest_type()
        if type_ == 'dont-pub':
            await callback.message.edit_text('У вас нет неопубликованных конкурсов', reply_markup=markup)
        if type_ == 'active':
            await callback.message.edit_text('У вас нет опубликованных конкурсов', reply_markup=markup)
        if type_ == 'archive':
            await callback.message.edit_text('У вас нет архивированных конкурсов', reply_markup=markup)


@router.callback_query(F.data.startswith('pagination-contests_'))
async def pagination(callback: types.CallbackQuery, state: FSMContext):
    """
    Пагинация
    :param callback:
    :param state:
    :return:
    """
    logging.info('pagination')
    state_data = await state.get_data()
    type_ = state_data['type']
    page = int(str(callback.data).split('_')[1])

    data = await admin_requests.get_contest_by_filter(type_)
    markup = await admin_keyboard.contests_buttons(data, page)
    if markup:
        await callback.message.edit_text('Выберите конкурс', reply_markup=markup)
    else:
        await callback.answer()


@router.callback_query(F.data.startswith('select-contest_'))
async def select_contest(callback: types.CallbackQuery, state: FSMContext):
    """
    Выбор конкурса
    :param callback:
    :param state:
    :return:
    """
    logging.info('select_contest')
    state_data_1 = await state.get_data()
    type_ = state_data_1['type']
    index = int(str(callback.data).split('_')[1])

    data = await admin_requests.get_contest_by_filter(type_)
    state_data = await admin_requests.get_contest_by_short_name(data[index])

    markup_post = await admin_keyboard.demo_button(state_data['button_text'])
    markup_settings = await admin_keyboard.contest_menu(state_data['is_active'], state_data['is_posted'], index)

    text = (f'{state_data["short_name"]}\n\n'
            f'{state_data["main_text"]}\n\n\n'
            f'# Дата публикации: {state_data["time_of_post"]}\n'
            f'# Кол-во победителей: {state_data["winners_cnt"]}')

    text_end = (f'{state_data["short_name"]}\n\n'
                f'{state_data["end_text"]}\n\n'
                f'Победители:\n')

    for i in range(state_data['winners_cnt']):
        text_end += f'{i + 1}) Победитель {i + 1}\n'

    text_end += f'\n\n# Дата подведения итогов: {state_data["time_of_end"]}'

    text_settings = 'Выберите действие'

    media_list = []
    media = None
    if state_data['media']:
        media = state_data['media'].split('|')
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

    await callback.message.delete()

    if len(media_list) > 1:
        print(1111)
        await callback.message.answer_media_group(media=media_list)
        await callback.message.answer(text, reply_markup=markup_post)
    elif len(media_list) == 0:
        print(123123)
        await callback.message.answer(text, reply_markup=markup_post)
    else:
        print(22222)
        if isinstance(media_list[0], InputMediaPhoto):
            await callback.message.answer_photo(photo=media[0].split(':')[1], caption=text, reply_markup=markup_post)
        else:
            await callback.message.answer_video(video=media[0].split(':')[1], caption=text, reply_markup=markup_post)

    await callback.message.answer(text_end)
    await callback.message.answer(text_settings, reply_markup=markup_settings)


@router.callback_query(F.data.startswith('delete-contest_'))
async def delete_contest(callback: types.CallbackQuery, state: FSMContext):
    """
    Удаление конкурса
    :param callback:
    :param state:
    :return:
    """
    logging.info('delete_contest')
    state_data_1 = await state.get_data()
    type_ = state_data_1['type']
    index = int(str(callback.data).split('_')[1])

    data = await admin_requests.get_contest_by_filter(type_)
    markup = await admin_keyboard.confirm_or_no_delete(index)
    await callback.message.edit_text(f'Вы уверены что хотите удалить конкурс: {data[index]}',
                                     reply_markup=markup)


@router.callback_query(F.data.startswith('cancel-delete_'))
async def cancel_delete(callback: types.CallbackQuery, state: FSMContext):
    """
    Отмена удаления
    :param callback:
    :param state:
    :return:
    """
    logging.info('cancel_delete')
    state_data_1 = await state.get_data()
    type_ = state_data_1['type']
    data = await admin_requests.get_contest_by_filter(type_)

    index = int(str(callback.data).split('_')[1])
    name = data[index]
    state_data = await admin_requests.get_contest_by_short_name(data[index])

    markup_settings = await admin_keyboard.contest_menu(state_data['is_active'], state_data['is_posted'], data.index(name))
    await callback.message.edit_text('Выберите действие', reply_markup=markup_settings)


@router.callback_query(F.data.startswith('confirm-delete_'))
async def confirm_delete(callback: types.CallbackQuery, state: FSMContext, bot: Bot):
    """
    Удаление конкурса
    :param callback:
    :param state:
    :param bot:
    :return:
    """
    logging.info('confirm_delete')
    state_data_1 = await state.get_data()
    type_ = state_data_1['type']
    index = int(str(callback.data).split('_')[1])
    data = await admin_requests.get_contest_by_filter(type_)

    name = data[index]
    users_list = await admin_requests.delete_contest(name)

    await callback.message.edit_text(f'✅ Конкурс "{name}" успешно удален')

    for user_id in users_list:
        try:
            await bot.send_message(chat_id=user_id, text=f'❌ Конкурс {name} был отменен, вы больше не являетесь участником')
        except:
            pass

@router.callback_query(F.data.startswith('winners_'))
async def get_winners(callback: types.CallbackQuery, state: FSMContext):
    """
    Получение списка победителей
    :param callback:
    :param state:
    :return:
    """
    logging.info('get_winners')
    state_data_1 = await state.get_data()
    type_ = state_data_1['type']

    index = int(str(callback.data).split('_')[1])
    data = await admin_requests.get_contest_by_filter(type_)
    name = data[index]

    winners = await admin_requests.get_winners_by_name(name)
    winners_list = winners.split('|')

    text = f'Победители конкурса: {name} 🎁\n\n'
    for user in winners_list[:-1]:
        text += f'{winners_list.index(user) + 1}) @{user}\n'

    markup = await admin_keyboard.back_button_redact(f'cancel-delete_{index}')
    await callback.message.edit_text(text, reply_markup=markup)


@router.callback_query(F.data.startswith('joiners_'))
async def select_users_in_contest(callback: types.CallbackQuery, state: FSMContext):
    """
    Вывод списка участников
    :param callback:
    :param state:
    :return:
    """
    logging.info('select_users_in_contest')
    state_data_1 = await state.get_data()
    type_ = state_data_1['type']

    index = int(str(callback.data).split('_')[1])
    data = await admin_requests.get_contest_by_filter(type_)
    name = data[index]

    users = await admin_requests.select_users_in_contest(name)
    text = f'👥 Участники конкурса: {name}:\n\n' + users


    markup = await admin_keyboard.back_button_redact(f'cancel-delete_{index}')
    await callback.message.edit_text(text, reply_markup=markup)


@router.message(Command('user'))
async def switch_to_user(message: types.Message):
    """
    Переключение на пользователя
    :param message:
    :return:
    """
    logging.info('switch_to_user')
    photo = await user_requests.get_badd_photo('hello')
    markup = await user_keyboard.main_buttons()
    await message.answer_photo(photo=photo,
                               caption='Привет! Добро пожаловать в Herbal Harbour 💚\n\n'
                                       'Мы создали этот бот, чтобы тебе было удобно и интересно. Здесь тебя ждут розыгрыши призов, свежие новости и полезные советы от нашей команды. Я помогу подобрать подходящие комплексы добавок и напомню о приёме, чтобы всё было максимально легко.\n\n'
                                       'И самое классное — наш главный конкурс! На кону — годовой запас ухода с Herbal Harbour! Представь: целый год оздоровления с Herbal Harbour!\n\n'
                                       'Выбери пункт меню 👇',
                               reply_markup=markup)


@router.message(Command('admin'))
async def switch_to_admin(message: types.Message):
    """
    Переключение обратно на админа
    :param message:
    :return:
    """
    logging.info('switch_to_admin')
    markup = await admin_keyboard.main_buttons()
    await message.answer('Вы администратор', reply_markup=markup)




















