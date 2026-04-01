from datetime import datetime

from aiogram import Bot, types, Router, F
from aiogram.fsm.context import FSMContext
from aiogram.fsm.state import State, StatesGroup, default_state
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


class FsmCreateContest(StatesGroup):
    main_text = State()
    media = State()
    date_of_post = State()
    date_of_end = State()
    button_text = State()
    end_text = State()
    winners_cnt = State()
    short_name = State()

    new_main_text = State()
    new_media = State()
    new_date_of_post = State()
    new_date_of_end = State()
    new_button_text = State()
    new_end_text = State()
    new_winners_cnt = State()
    new_short_name = State()


@router.message(F.text == 'Создать конкурс 🎁')
async def start_create_contest(message: types.Message, state: FSMContext):
    """
    Начало создания нового конкурса
    :param message:
    :param state:
    :return:
    """
    logging.info('start_create_contest')
    await state.clear()
    await state.set_state(FsmCreateContest.main_text)
    await message.answer('Введите текст для поста')


@router.message(StateFilter(FsmCreateContest.main_text))
async def get_text(message: types.Message, state: FSMContext):
    """
    Получение главного текста
    :param message:
    :param state:
    :return:
    """
    logging.info('get_text')
    if message.text:
        markup = await admin_keyboard.media_buttons()
        await state.update_data(main_text=str(message.text))
        await state.update_data(media='')
        await state.set_state(FsmCreateContest.media)
        await message.answer('Можете добавить к посту фото/видео (не более 10 штук)', reply_markup=markup)
    else:
        await message.answer('❌ Вы отправили не текст, попробуйте еще раз ')


@router.message(StateFilter(FsmCreateContest.media))
async def get_media(message: types.Message, state: FSMContext):
    """
    Получение фото/видео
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
            markup = await admin_keyboard.next_button()
            await message.answer('✅ Медиафайлы добавлены, нажмите на кнопку чтобы продолжить', reply_markup=markup)

    elif message.photo:
        file_id = f'photo:{message.photo[-1].file_id}|'
        media += file_id

        await state.update_data(media=media)
        if len(media.split('|')) == 2:
            markup = await admin_keyboard.next_button()
            await message.answer('✅ Медиафайлы добавлены, нажмите на кнопку чтобы продолжить', reply_markup=markup)

    else:
        await message.answer('Вы отправили не фото/видео, попробуйте еще раз')


@router.callback_query(or_f(F.data == 'confirm-photo', F.data == 'scip-photos'))
async def confirm_photo(callback: types.CallbackQuery, state: FSMContext):
    """
    Подтверждение фотографий
    :param callback:
    :param state:
    :return:
    """
    logging.info('confirm_photo')
    markup = await admin_keyboard.back_button('photo')
    await state.set_state(FsmCreateContest.date_of_post)
    await callback.message.edit_text('Введите дату публикации поста в формате: ДД.MM.ГГГГ ЧЧ.MM по МСК', reply_markup=markup)


@router.message(StateFilter(FsmCreateContest.date_of_post))
async def get_date(message: types.Message, state: FSMContext):
    """
    Получение даты поста
    :param message:
    :param state:
    :return:
    """
    logging.info('get_date')
    date_full = str(message.text)
    try:
        date = date_full.split(' ')[0]
        time = date_full.split(' ')[1]

        day = int(date.split('.')[0])
        month = int(date.split('.')[1])
        year = int(date.split('.')[2])

        hours = int(time.split(':')[0])
        minutes = int(time.split(':')[1])

        date_now = datetime.now()
        date_datetime = datetime.strptime(date_full, "%d.%m.%Y %H:%M")


        if date_datetime > date_now:
            markup = await admin_keyboard.back_button('time-of-post')
            await state.update_data(time_of_post=date_full)
            await state.set_state(FsmCreateContest.date_of_end)
            await message.answer('Введите дату подведения итогов конкурса в формате: ДД.MM.ГГГГ ЧЧ:MM', reply_markup=markup)
        else:
            markup = await admin_keyboard.back_button('photo')
            await message.answer('❌ Введена некорректная дата, попробуйте еще раз', reply_markup=markup)

    except Exception as e:
        markup = await admin_keyboard.back_button('photo')
        await message.answer('❌ Введена некорректная дата, попробуйте еще раз', reply_markup=markup)


@router.message(StateFilter(FsmCreateContest.date_of_end))
async def gat_date_of_end(message: types.Message, state: FSMContext):
    """
    Получение даты подведения итогов
    :param message:
    :param state:
    :return:
    """
    logging.info('gat_date_of_end')
    date_full = str(message.text)
    try:
        date = date_full.split(' ')[0]
        time = date_full.split(' ')[1]

        day = int(date.split('.')[0])
        month = int(date.split('.')[1])
        year = int(date.split('.')[2])

        hours = int(time.split(':')[0])
        minutes = int(time.split(':')[1])

        date_now = datetime.now()
        date_datetime = datetime.strptime(date_full, "%d.%m.%Y %H:%M")

        if date_datetime > date_now:
            markup = await admin_keyboard.back_button('time-of-end')
            await state.update_data(time_of_end=date_full)
            await state.set_state(FsmCreateContest.button_text)
            await message.answer('Введите текст который будет отображаться в кнопке под постом',
                                 reply_markup=markup)
        else:
            markup = await admin_keyboard.back_button('time-of-post')
            await message.answer('❌ Введена некорректная дата, попробуйте еще раз', reply_markup=markup)

    except Exception as e:
        print(e)
        markup = await admin_keyboard.back_button('time-of-post')
        await message.answer('❌ Введена некорректная дата, попробуйте еще раз', reply_markup=markup)


@router.message(StateFilter(FsmCreateContest.button_text))
async def get_button_text(message: types.Message, state: FSMContext):
    """
    Полдучение текста для кнопки
    :param message:
    :param state:
    :return:
    """
    logging.info('get_button_text')
    markup = await admin_keyboard.back_button('button-text')
    await state.update_data(button_text=str(message.text))
    await state.set_state(FsmCreateContest.end_text)
    await message.answer('Введите текст который будет отображаться при подведении итогов' ,reply_markup=markup)


@router.message(StateFilter(FsmCreateContest.end_text))
async def get_end_text(message: types.Message, state: FSMContext):
    """
    Получение текста для подведения итогов
    :param message:
    :param state:
    :return:
    """
    logging.info('get_end_text')
    markup = await admin_keyboard.back_button('end-text')
    await state.update_data(end_text=str(message.text))
    await state.set_state(FsmCreateContest.winners_cnt)
    await message.answer('Введите кол-во победителей', reply_markup=markup)


@router.message(StateFilter(FsmCreateContest.winners_cnt))
async def get_winners_cnt(message: types.Message, state: FSMContext):
    """
    Получение кол-ва победтилелей
    :param message:
    :param state:
    :return:
    """
    logging.info('get_winners_cnt')
    try:
        cnt = int(message.text)
        markup = await admin_keyboard.back_button('winners-cnt')
        await state.update_data(winners_cnt=cnt)
        await state.set_state(FsmCreateContest.short_name)
        await message.answer('Введите заголовок конкурса, например: "Розыгрыш омега-3" или "Конкурс на набор бадов"',
                             reply_markup=markup)
    except:
        markup = await admin_keyboard.back_button('winners-cnt')
        await message.answer('❌ Введено некорректное кол-во победителей, попробуйте еще раз',
                             reply_markup=markup)


@router.callback_query(F.data.startswith('back-to-create-post_'))
async def back_button(callback: types.CallbackQuery, state: FSMContext):
    """
    Обработка кнопок назад
    :param callback:
    :param state:
    :return:
    """
    logging.info('back_button')
    flag = str(callback.data).split('_')[1]
    match flag:
        case 'main-text':
            await state.set_state(FsmCreateContest.main_text)
            await callback.message.edit_text('Введите текст для поста')
        case 'photo':
            markup = await admin_keyboard.media_buttons()
            await state.update_data(media='')
            await state.set_state(FsmCreateContest.media)
            await callback.message.edit_text('Можете добавить к посту фото/видео (не более 10 штук)', reply_markup=markup)
        case 'time-of-post':
            markup = await admin_keyboard.back_button('photo')
            await state.set_state(FsmCreateContest.date_of_post)
            await callback.message.edit_text('Введите дату публикации поста в формате: ДД.MM.ГГГГ ЧЧ.MM по МСК',
                                     reply_markup=markup)
        case 'time-of-end':
            markup = await admin_keyboard.back_button('time-of-post')
            await state.set_state(FsmCreateContest.date_of_end)
            await callback.message.edit_text('Введите дату подведения итогов конкурса в формате: ДД.MM.ГГГГ ЧЧ:MM', reply_markup=markup)
        case 'button-text':
            markup = await admin_keyboard.back_button('time-of-end')
            await state.set_state(FsmCreateContest.button_text)
            await callback.message.edit_text('Введите текст который будет отображаться в кнопке под постом',
                         reply_markup=markup)
        case 'end-text':
            markup = await admin_keyboard.back_button('button-text')
            await state.set_state(FsmCreateContest.end_text)
            await callback.message.edit_text('Введите текст который будет отображаться при подведении итогов', reply_markup=markup)
        case 'winners-cnt':
            markup = await admin_keyboard.back_button('end-text')
            await state.set_state(FsmCreateContest.winners_cnt)
            await callback.message.edit_text('Введите кол-во победителей', reply_markup=markup)

@router.message(StateFilter(FsmCreateContest.short_name))
async def get_short_name(message: types.Message, state: FSMContext):
    """
    Получение короткого имени
    :param message:
    :param state:
    :return:
    """
    logging.info('get_short_name')
    short_name = str(message.text)

    check = await admin_requests.check_short_name(short_name)
    if check:
        await message.answer('Конкурс с таким кратким описанием уже есть, введите другое')
    else:
        await state.update_data(short_name=short_name)
        await state.set_state(default_state)
        state_data = await state.get_data()

        markup_post = await admin_keyboard.demo_button(state_data['button_text'])
        markup_settings = await admin_keyboard.settings_buttons()

        text = (f'{state_data["short_name"]}\n\n'
                f'{state_data["main_text"]}\n\n\n'
                f'# Дата публикации: {state_data["time_of_post"]}\n'
                f'# Кол-во победителей: {state_data["winners_cnt"]}')

        text_end = (f'{state_data["short_name"]}\n\n'
                    f'{state_data["end_text"]}\n\n'
                    f'Победители:\n')

        for i in range(state_data['winners_cnt']):
            text_end += f'{i+1}) Победитель {i+1}\n'

        text_end += f'\n\n# Дата подведения итогов: {state_data["time_of_end"]}'

        text_settings = 'Вот тут будут выглядеть ваши посты в канале, выберите действие:'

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

        if len(media_list) > 1:
            print(1111)
            await message.answer_media_group(media=media_list)
            await message.answer(text, reply_markup=markup_post)
        elif len(media_list) == 0:
            print(123123)
            await message.answer(text, reply_markup=markup_post)
        else:
            print(22222)
            if isinstance(media_list[0], InputMediaPhoto):
                await message.answer_photo(photo=media[0].split(':')[1], caption=text, reply_markup=markup_post)
            else:
                await message.answer_video(video=media[0].split(':')[1], caption=text, reply_markup=markup_post)

        await message.answer(text_end)
        await message.answer(text_settings, reply_markup=markup_settings)


@router.callback_query(F.data == 'redact-post-pre')
async def redact_post(callback: types.CallbackQuery, state: FSMContext):
    """
    Редактирование поста
    :param callback:
    :param state:
    :return:
    """
    logging.info('redact_post')
    markup = await admin_keyboard.redact_post()
    await state.set_state(default_state)
    await callback.message.edit_text('Выберите раздел который хотите отредактировать', reply_markup=markup)


@router.callback_query(F.data.startswith('select-redact_'))
async def select_type_of_redact(callback: types.CallbackQuery, state: FSMContext):
    """
    Выбор элемента для редактирования
    :param callback:
    :param state:
    :return:
    """
    logging.info('select_type_of_redact')
    flag = str(callback.data).split('_')[1]
    markup = await admin_keyboard.back_button_redact('redact-post-pre')
    match flag:
        case 'main-text':
            await state.set_state(FsmCreateContest.new_main_text)
            await callback.message.edit_text('Введите новый текст для поста', reply_markup=markup)
        case 'photo':
            await state.set_state(FsmCreateContest.new_media)
            await state.update_data(new_media='')
            await callback.message.edit_text('Отправьте новые фото/видео', reply_markup=markup)
        case 'time-of-post':
            await state.set_state(FsmCreateContest.new_date_of_post)
            await callback.message.edit_text('Отправьте новую дату публикации поста', reply_markup=markup)
        case 'time-of-end':
            await state.set_state(FsmCreateContest.new_date_of_end)
            await callback.message.edit_text('Введите новую дату подведения итогов', reply_markup=markup)
        case 'button-text':
            await state.set_state(FsmCreateContest.new_button_text)
            await callback.message.edit_text('Введите новый текст для кнопки', reply_markup=markup)
        case 'end-text':
            await state.set_state(FsmCreateContest.new_end_text)
            await callback.message.edit_text('Введите новый текст для подведения итогов', reply_markup=markup)
        case 'winners-cnt':
            await state.set_state(FsmCreateContest.new_winners_cnt)
            await callback.message.edit_text('Введите новое кол-во победителей', reply_markup=markup)
        case 'short-name':
            await state.set_state(FsmCreateContest.new_short_name)
            await callback.message.edit_text('Введите новое краткое описание', reply_markup=markup)


@router.message(StateFilter(FsmCreateContest.new_main_text))
async def get_new_main_text(message: types.Message, state: FSMContext):
    """
    Получение нового текста для поста
    :param message:
    :param state:
    :return:
    """
    logging.info('get_new_main_text')
    await state.update_data(main_text=str(message.text))
    await show_post_after_redact(message, state)


@router.message(StateFilter(FsmCreateContest.new_media))
async def get_new_media(message: types.Message, state: FSMContext):
    """
    Получение новых фото
    :param message:
    :param state:
    :return:
    """
    logging.info('get_new_media')
    state_data = await state.get_data()
    media = state_data['new_media']

    if message.video:
        file_id = f'video:{message.video.file_id}|'
        media += file_id

        await state.update_data(new_media=media)
        if len(media.split('|')) == 2:
            markup = await admin_keyboard.redact_photo()
            await message.answer('✅ Медиафайлы добавлены, нажмите на кнопку чтобы продолжить', reply_markup=markup)

    elif message.photo:
        file_id = f'photo:{message.photo[-1].file_id}|'
        media += file_id

        await state.update_data(new_media=media)
        if len(media.split('|')) == 2:
            markup = await admin_keyboard.redact_photo()
            await message.answer('✅ Медиафайлы добавлены, нажмите на кнопку чтобы продолжить', reply_markup=markup)

    else:
        markup = await admin_keyboard.back_button_redact('redact-post-pre')
        await message.answer('Вы отправили не фото/видео, попробуйте еще раз', reply_markup=markup)


@router.message(StateFilter(FsmCreateContest.new_date_of_post))
async def get_new_date_of_post(message: types.Message, state: FSMContext):
    """
    Получение новой даты публикации
    :param message:
    :param state:
    :return:
    """
    logging.info('get_new_date_of_post')
    date_full = str(message.text)
    try:
        date = date_full.split(' ')[0]
        time = date_full.split(' ')[1]

        day = int(date.split('.')[0])
        month = int(date.split('.')[1])
        year = int(date.split('.')[2])

        hours = int(time.split(':')[0])
        minutes = int(time.split(':')[1])

        date_now = datetime.now()
        date_datetime = datetime.strptime(date_full, "%d.%m.%Y %H:%M")
        if date_datetime > date_now:
            await state.update_data(time_of_post=date_full)
            await show_post_after_redact(message, state)
        else:
            markup = await admin_keyboard.back_button_redact('redact-post-pre')
            await message.answer('❌ Введена некорректная дата, попробуйте еще раз', reply_markup=markup)
    except Exception as e:
        print(e)
        markup = await admin_keyboard.back_button_redact('redact-post-pre')
        await message.answer('❌ Введена некорректная дата, попробуйте еще раз', reply_markup=markup)


@router.message(StateFilter(FsmCreateContest.new_date_of_end))
async def get_new_date_of_end(message: types.Message, state: FSMContext):
    """
    Получение нового времени подведения итогов
    :param message:
    :param state:
    :return:
    """
    logging.info('')
    date_full = str(message.text)
    try:
        date = date_full.split(' ')[0]
        time = date_full.split(' ')[1]

        day = int(date.split('.')[0])
        month = int(date.split('.')[1])
        year = int(date.split('.')[2])

        hours = int(time.split(':')[0])
        minutes = int(time.split(':')[1])

        date_now = datetime.now()
        date_datetime = datetime.strptime(date_full, "%d.%m.%Y %H:%M")

        if date_datetime > date_now:
            await state.update_data(time_of_end=date_full)
            await show_post_after_redact(message, state)
        else:
            markup = await admin_keyboard.back_button_redact('redact-post-pre')
            await message.answer('❌ Введена некорректная дата, попробуйте еще раз', reply_markup=markup)

    except Exception as e:
        print(e)
        markup = await admin_keyboard.back_button_redact('redact-post-pre')
        await message.answer('❌ Введена некорректная дата, попробуйте еще раз', reply_markup=markup)


@router.message(StateFilter(FsmCreateContest.new_button_text))
async def get_new_button_text(message: types.Message, state: FSMContext):
    """
    Получение нового текста для кнопки
    :param message:
    :param state:
    :return:
    """
    logging.info('get_new_button_text')
    await state.update_data(button_text=str(message.text))
    await show_post_after_redact(message, state)


@router.message(StateFilter(FsmCreateContest.new_end_text))
async def get_new_end_text(message: types.Message, state: FSMContext):
    """
    Получение нового текста для подведения итогов
    :param message:
    :param state:
    :return:
    """
    logging.info('get_new_end_text')
    await state.update_data(end_text=str(message.text))
    await show_post_after_redact(message, state)


@router.message(StateFilter(FsmCreateContest.new_winners_cnt))
async def get_new_winners_cnt(message: types.Message, state: FSMContext):
    """
    Плучение нового кол-ва победителей
    :param message:
    :param state:
    :return:
    """
    logging.info('get_new_winners_cnt')
    markup = await admin_keyboard.back_button_redact('redact-post-pre')
    try:
        winners_cnt = int(message.text)
        await state.update_data(winners_cnt=winners_cnt)
        await show_post_after_redact(message, state)
    except:
        await message.answer('❌ Введено некорректное кол-во победителей, попробуйте еще раз', reply_markup=markup)


@router.message(StateFilter(FsmCreateContest.new_short_name))
async def get_new_short_name(message: types.Message, state: FSMContext):
    """
    Получение нового краткого описания
    :param message:
    :param state:
    :return:
    """
    logging.info('get_new_short_name')
    await state.update_data(short_name=str(message.text))
    await show_post_after_redact(message, state)


@router.callback_query(F.data == 'confirm-photo-redact')
async def confirm_redact_photo(callback: types.CallbackQuery, state: FSMContext):
    """
    Подтсврждение новых фото
    :param callback:
    :param state:
    :return:
    """
    logging.info('confirm_redact_photo')
    state_data = await state.get_data()
    new_media = state_data['new_media']
    await state.update_data(media=new_media)

    await callback.message.delete()
    await show_post_after_redact(callback.message, state)


@router.callback_query(F.data == 'back-to-select-redact')
async def back_to_choice(callback: types.CallbackQuery):
    """
    Назад в меню
    :param callback:
    :return:
    """
    logging.info('back_to_choice')
    markup = await admin_keyboard.settings_buttons()
    await callback.message.edit_text('Вот тут будут выглядеть ваши посты в канале, выберите действие:',
                                     reply_markup=markup)


@router.message(F.text == '1231-902==l3123123')
async def show_post_after_redact(message: types.Message, state: FSMContext):
    """
    Показ поста после редактирования
    :param message:
    :param state:
    :return:
    """
    logging.info('show_post_after_redact')
    await state.set_state(default_state)
    state_data = await state.get_data()

    markup_post = await admin_keyboard.demo_button(state_data['button_text'])
    markup_settings = await admin_keyboard.redact_post()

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

    text_settings = 'Вот тут будут выглядеть ваши посты в канале, выберите действие:'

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

    if len(media_list) > 1:
        await message.answer_media_group(media=media_list)
        await message.answer(text, reply_markup=markup_post)
    elif len(media_list) == 0:
        await message.answer(text, reply_markup=markup_post)
    else:
        if isinstance(media_list[0], InputMediaPhoto):
            await message.answer_photo(photo=media[0].split(':')[1], caption=text, reply_markup=markup_post)
        else:
            await message.answer_video(video=media[0].split(':')[1], caption=text, reply_markup=markup_post)

    await message.answer(text_end)
    await message.answer(text_settings, reply_markup=markup_settings)




@router.callback_query(F.data == 'end-of-create-post')
async def end_of_create_post(callback: types.CallbackQuery, state: FSMContext):
    """
    Занесение поста в бд
    :param callback:
    :param state:
    :return:
    """
    logging.info('end_of_create_post')
    state_data = await state.get_data()
    try:
        del state_data['new_media']
    except:
        pass

    await admin_requests.create_new_post(state_data)
    await callback.message.edit_text('Пост успешно создан ✅')
    await state.clear()
    await state.set_state(default_state)














































