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

admin_ids = str(config.tg_bot.admin_ids).split(',')

def extract_arg(arg):
    return arg.split()[1:]


@router.message(Command('start'), F.chat.type == 'private')
async def start(message: types.Message, state: FSMContext, bot: Bot):
    """
    Старт
    :param message:
    :param state:
    :param bot:
    :return:
    """
    logging.info('start')
    await state.clear()
    user_id = str(message.from_user.id)

    if user_id in admin_ids:
        command = extract_arg(message.text)

        if command and command[0].split('_')[0] == 'contest':
            check = await user_requests.check_user_in_contest(int(user_id), command[0].split('_')[1])
            print(check)
            if check == False:
                video = await user_requests.get_videos('start')
                markup = await user_keyboard.contest_buttons()
                text = 'Супер! Ниже ты можешь узнать больше информации о конкурсе и подтвердить свое участие 👇'
                media = [InputMediaVideo(media=video)]
                await state.update_data(contest_id=command[0].split('_')[1])
                await message.answer_media_group(media=media)
                await message.answer(text=text, reply_markup=markup)
            elif check == True:
                photo = await user_requests.get_badd_photo('hello')
                markup = await user_keyboard.main_buttons()
                await message.answer_photo(photo=photo,
                                           caption='Привет! Добро пожаловать в Herbal Harbour 💚\n\n'
                                                   'Мы создали этот бот, чтобы тебе было удобно и интересно. Здесь тебя ждут розыгрыши призов, свежие новости и полезные советы от нашей команды. Я помогу подобрать подходящие комплексы добавок и напомню о приёме, чтобы всё было максимально легко.\n\n'
                                                   'И самое классное — наш главный конкурс! На кону — годовой запас ухода с Herbal Harbour! Представь: целый год оздоровления с Herbal Harbour!\n\n'
                                                   'Выбери пункт меню 👇',
                                           reply_markup=markup)

            else:
                video = await user_requests.get_videos('end')
                print(123123)
                text = (f'Ты уже участвуешь в конкурсе 💚 \n'
                        f'Победителей объявим {check} в нашем Telegram-канале — не пропусти этот момент💫 Оставайся с нами 🌿')
                await message.answer_video(video=video,
                                           caption=text)


        else:
            markup = await admin_keyboard.main_buttons()
            await message.answer('Вы администратор', reply_markup=markup)

    else:
        command = extract_arg(message.text)
        if command and command[0] == 'qr':
            user = await user_requests.check_user(int(user_id))
            if user:
                try:
                    check = await bot.get_chat_member(chat_id=config.tg_bot.group_id, user_id=int(user_id))
                    check = check.__dict__
                    if check['status'] != 'kicked' and check['status'] != 'left':
                        photo = await user_requests.get_badd_photo('hello')
                        markup = await user_keyboard.main_buttons()
                        await message.answer_photo(photo=photo,
                                                   caption='Привет! Добро пожаловать в Herbal Harbour 💚\n\n'
                                                           'Мы создали этот бот, чтобы тебе было удобно и интересно. Здесь тебя ждут розыгрыши призов, свежие новости и полезные советы от нашей команды. Я помогу подобрать подходящие комплексы добавок и напомню о приёме, чтобы всё было максимально легко.\n\n'
                                                           'И самое классное — наш главный конкурс! На кону — годовой запас ухода с Herbal Harbour! Представь: целый год оздоровления с Herbal Harbour!\n\n'
                                                           'Выбери пункт меню 👇',
                                                   reply_markup=markup)
                    else:
                        await message.answer('📍 Для использования бота необходимо быть подписанным на <a href="https://t.me/herbalharbour">канал</a>')
                except Exception as e:
                    await message.answer('📍 Для использования бота необходимо быть подписанным на <a href="https://t.me/herbalharbour">канал</a>')
            else:
                markup = await user_keyboard.confirm_button(True)
                await message.answer('📋 Согласно 152-ФЗ, нам требуется ваше согласие на обработку персональных данных. '
                                     'Ознакомьтесь, пожалуйста, с <a href="https://drive.google.com/drive/folders/1LvE1l3WIr9AFXM3TdPYhqws3CrYqrhiU?usp=sharing">Документами</a> и нажмите кнопку ниже 👇',
                                     reply_markup=markup)


        elif command and command[0].split('_')[0] == 'contest':
            await state.update_data(contest_id=command[0].split('_')[1])
            user = await user_requests.check_user(int(user_id))
            await state.update_data(contest_id=command[0].split('_')[1])
            if user:
                check = await user_requests.check_user_in_contest(int(user_id), command[0].split('_')[1])
                print(check)
                if check == False:
                    video = await user_requests.get_videos('start')
                    markup = await user_keyboard.contest_buttons()
                    text = 'Супер! Ниже ты можешь узнать больше информации о конкурсе и подтвердить свое участие 👇'
                    media = [InputMediaVideo(media=video)]
                    await message.answer_media_group(media=media)
                    await message.answer(text=text, reply_markup=markup)
                elif check == True:
                    photo = await user_requests.get_badd_photo('hello')
                    markup = await user_keyboard.main_buttons()
                    await message.answer_photo(photo=photo,
                                               caption='Привет! Добро пожаловать в Herbal Harbour 💚\n\n'
                                                       'Мы создали этот бот, чтобы тебе было удобно и интересно. Здесь тебя ждут розыгрыши призов, свежие новости и полезные советы от нашей команды. Я помогу подобрать подходящие комплексы добавок и напомню о приёме, чтобы всё было максимально легко.\n\n'
                                                       'И самое классное — наш главный конкурс! На кону — годовой запас ухода с Herbal Harbour! Представь: целый год оздоровления с Herbal Harbour!\n\n'
                                                       'Выбери пункт меню 👇',
                                               reply_markup=markup)

                else:
                    video = await user_requests.get_videos('end')
                    print(123123)
                    text = (f'Ты уже участвуешь в конкурсе 💚 \n'
                            f'Победителей объявим {check} в нашем Telegram-канале — не пропусти этот момент💫 Оставайся с нами 🌿')
                    await message.answer_video(video=video,
                                               caption=text)

            else:
                markup = await user_keyboard.confirm_button_event(command[0].split('_')[1])
                await message.answer(
                    '📋 Согласно 152-ФЗ, нам требуется ваше согласие на обработку персональных данных. '
                    'Ознакомьтесь, пожалуйста, с <a href="https://drive.google.com/drive/folders/1LvE1l3WIr9AFXM3TdPYhqws3CrYqrhiU?usp=sharing">Документами</a> и нажмите кнопку ниже 👇',
                    reply_markup=markup)

        else:
            user = await user_requests.check_user(int(user_id))
            if user:
                try:
                    check = await bot.get_chat_member(chat_id=config.tg_bot.group_id, user_id=int(user_id))
                    check = check.__dict__
                    if check['status'] != 'kicked' and check['status'] != 'left':
                        photo = await user_requests.get_badd_photo('hello')
                        markup = await user_keyboard.main_buttons()
                        await message.answer_photo(photo=photo,
                                                   caption='Привет! Добро пожаловать в Herbal Harbour 💚\n\n'
                                                           'Мы создали этот бот, чтобы тебе было удобно и интересно. Здесь тебя ждут розыгрыши призов, свежие новости и полезные советы от нашей команды. Я помогу подобрать подходящие комплексы добавок и напомню о приёме, чтобы всё было максимально легко.\n\n'
                                                           'И самое классное — наш главный конкурс! На кону — годовой запас ухода с Herbal Harbour! Представь: целый год оздоровления с Herbal Harbour!\n\n'
                                                           'Выбери пункт меню 👇',
                                                   reply_markup=markup)
                    else:
                        await message.answer('📍 Для использования бота необходимо быть подписанным на <a href="https://t.me/herbalharbour">канал</a>')
                except Exception as e:
                    await message.answer('📍 Для использования бота необходимо быть подписанным на <a href="https://t.me/herbalharbour">канал</a>')

            else:
                markup = await user_keyboard.confirm_button(False)
                await message.answer(
                    '📋 Согласно 152-ФЗ, нам требуется ваше согласие на обработку персональных данных. '
                    'Ознакомьтесь, пожалуйста, с <a href="https://drive.google.com/drive/folders/1LvE1l3WIr9AFXM3TdPYhqws3CrYqrhiU?usp=sharing">Документами</a> и нажмите кнопку ниже 👇',
                    reply_markup=markup)


@router.callback_query(F.data.startswith('confirm-user_'))
async def confirm_button(callback: types.CallbackQuery, bot: Bot):
    """
    Подтвепждение
    :param callback:
    :param bot:
    :return:
    """
    logging.info('confirm_button')
    user_id = int(callback.from_user.id)
    username = str(callback.from_user.username)
    markup = await user_keyboard.main_buttons()

    if callback.data == 'confirm-user_yes-qr':
        try:
            check = await bot.get_chat_member(chat_id=config.tg_bot.group_id, user_id=int(user_id))
            check = check.__dict__
            if check['status'] != 'kicked' and check['status'] != 'left':
                await user_requests.add_new_user(user_id, username, True)
                await callback.message.delete()
                photo = await user_requests.get_badd_photo('hello')
                markup = await user_keyboard.main_buttons()
                await callback.message.answer_photo(photo=photo,
                                           caption='Привет! Добро пожаловать в Herbal Harbour 💚\n\n'
                                                   'Мы создали этот бот, чтобы тебе было удобно и интересно. Здесь тебя ждут розыгрыши призов, свежие новости и полезные советы от нашей команды. Я помогу подобрать подходящие комплексы добавок и напомню о приёме, чтобы всё было максимально легко.\n\n'
                                                   'И самое классное — наш главный конкурс! На кону — годовой запас ухода с Herbal Harbour! Представь: целый год оздоровления с Herbal Harbour!\n\n'
                                                   'Выбери пункт меню 👇',
                                           reply_markup=markup)

            else:
                markup = await user_keyboard.confirm_subs_button(True)
                await callback.message.edit_text('📍 Для использования бота необходимо быть подписанным на <a href="https://t.me/herbalharbour">канал</a>', reply_markup=markup)
        except Exception as e:
            markup = await user_keyboard.confirm_subs_button(True)
            await callback.message.edit_text('📍 Для использования бота необходимо быть подписанным на <a href="https://t.me/herbalharbour">канал</a>', reply_markup=markup)

    elif callback.data.startswith('confirm-user_yes-event_'):
        event = str(callback.data).split('_')[2]

        try:
            check = await bot.get_chat_member(chat_id=config.tg_bot.group_id, user_id=int(user_id))
            check = check.__dict__
            if check['status'] != 'kicked' and check['status'] != 'left':
                await user_requests.add_new_user(user_id, username, False)
                await callback.message.delete()

                video = await user_requests.get_videos('start')
                markup = await user_keyboard.contest_buttons()
                text = 'Супер! Ниже ты можешь узнать больше информации о конкурсе и подтвердить свое участие 👇'
                media = [InputMediaVideo(media=video)]
                await callback.message.answer_media_group(media=media)
                await callback.message.answer(text=text, reply_markup=markup)

            else:
                markup = await user_keyboard.confirm_button_event_sub(event)
                await callback.message.edit_text('📍 Для использования бота необходимо быть подписанным на <a href="https://t.me/herbalharbour">канал</a>', reply_markup=markup)
        except Exception as e:
            markup = await user_keyboard.confirm_button_event_sub(event)
            await callback.message.edit_text('📍 Для использования бота необходимо быть подписанным на <a href="https://t.me/herbalharbour">канал</a>', reply_markup=markup)

    else:
        try:
            check = await bot.get_chat_member(chat_id=config.tg_bot.group_id, user_id=int(user_id))
            check = check.__dict__
            if check['status'] != 'kicked' and check['status'] != 'left':
                await user_requests.add_new_user(user_id, username, False)
                await callback.message.delete()

                photo = await user_requests.get_badd_photo('hello')
                markup = await user_keyboard.main_buttons()
                await callback.message.answer_photo(photo=photo,
                                           caption='Привет! Добро пожаловать в Herbal Harbour 💚\n\n'
                                                   'Мы создали этот бот, чтобы тебе было удобно и интересно. Здесь тебя ждут розыгрыши призов, свежие новости и полезные советы от нашей команды. Я помогу подобрать подходящие комплексы добавок и напомню о приёме, чтобы всё было максимально легко.\n\n'
                                                   'И самое классное — наш главный конкурс! На кону — годовой запас ухода с Herbal Harbour! Представь: целый год оздоровления с Herbal Harbour!\n\n'
                                                   'Выбери пункт меню 👇',
                                           reply_markup=markup)

            else:
                markup = await user_keyboard.confirm_subs_button(True)
                await callback.message.edit_text('📍 Для использования бота необходимо быть подписанным на <a href="https://t.me/herbalharbour">канал</a>', reply_markup=markup)
        except Exception as e:
            markup = await user_keyboard.confirm_subs_button(True)
            await callback.message.edit_text('📍 Для использования бота необходимо быть подписанным на <a href="https://t.me/herbalharbour">канал</a>', reply_markup=markup)


@router.callback_query(F.data == 'about-contest')
async def about_contest(callback: types.CallbackQuery, bot: Bot):
    """
    О розыгрыше
    :param callback:
    :param bot:
    :return:
    """
    logging.info('about_contest')
    video = await user_requests.get_videos('faq')
    markup = await user_keyboard.back_to_contest_button()
    text = ('FAQ\n\n'
            '📍 Куда доставляются призы?\n'
            'Мы отправляем призы в любой город России и Беларуси.\n\n'
            '🗓Когда объявляются результаты конкурса?\n'
            'Список победителей публикуется в нашем Telegram-канале через 28 дней после публикации конкурса.\n\n'
            'Какие призы разыгрываются?\n'
            '🏆1 место — годовой запас нашей продукции (1 продукт на выбор)\n'
            '🥈2 место — набор коллагенов для здоровья суставов и красоты кожи, волос и ногтей (3 коллагена разных вкусов)\n'
            '🥉3 место — набор коллаген мармеладные мишки и мультивитамины мармеладные мишки\n\n'
            '🎁 4-5 место — магний B6\n\n'
            '✅ Как я узнаю о выигрыше?\n'
            'Мы отметим тебя в посте с результатами. После публикации в течение двух рабочих дней менеджер свяжется с тобой для уточнения деталей доставки.\n'
            'Мы всегда на связи 10:00-20:00 (по МСК).\n\n'
            '🎲 Как выбираются победители?\n'
            'Победителей определяет бот-рандомайзер среди всех, кто выполнил условия конкурса.\n'
            'Наша команда не вмешивается в процесс — всё происходит честно и автоматически.\n\n'
            '👀 Можно ли участвовать каждый раз?\n'
            'Да! Когда выходит новый пост с конкурсом, нужно подтвердить участие — даже если ты уже участвовала ранее.\n\n'
            '🎯 Можно ли увеличить шансы на победу?\n'
            'У всех участников равные шансы.\n'
            'Количество товаров или вкладышей не влияет на результат.\n'
            'Один аккаунт может участвовать только один раз на одном конкурсе.')
    await bot.edit_message_media(media=InputMediaVideo(media=video), chat_id=callback.message.chat.id, message_id=callback.message.message_id - 1)
    await callback.message.edit_text(text=text, reply_markup=markup)


@router.callback_query(F.data == 'BACK-to-hello-contest')
async def back_to_hello_video(callback: types.CallbackQuery, bot: Bot):
    """
    Возврат к привтевеннуму соощенияб
    :param callback:
    :param bot:
    :return:
    """
    logging.info('back_to_hello_video')
    video = await user_requests.get_videos('start')
    markup = await user_keyboard.contest_buttons()
    text = 'Супер! Ниже ты можешь узнать больше информации о конкурсе и подтвердить свое участие 👇'
    await bot.edit_message_media(media=InputMediaVideo(media=video),
                                 chat_id=callback.message.chat.id,
                                 message_id=callback.message.message_id - 1)
    await callback.message.edit_text(text=text, reply_markup=markup)


@router.callback_query(F.data == 'want-to-contest')
async def want_to_contest(callback: types.CallbackQuery, state: FSMContext, bot: Bot):
    """
    Участие в конкурсе
    :param callback:
    :param state:
    :param bot:
    :return:
    """
    logging.info('want_to_contest')
    user_id = int(callback.from_user.id)
    username = str(callback.from_user.username)
    try:
        check = await bot.get_chat_member(chat_id=config.tg_bot.group_id, user_id=user_id)
        check = check.__dict__
        if not (check['status'] != 'kicked' and check['status'] != 'left'):
            video = await user_requests.get_videos('steps')
            markup = await user_keyboard.check_subs_contest(f'https://t.me/{config.tg_bot.group_id}')
            text = ('3 шага для участия в конкурсе:\n'
                '🌸 Подпишись на наш Telegram-канал Herbal Harbour\n'
                '🌺 Вернись сюда и нажми «Готово!»')
            await bot.edit_message_media(media=InputMediaVideo(media=video),
                                     chat_id=callback.message.chat.id,
                                     message_id=callback.message.message_id - 1)
            await callback.message.edit_text(text=text, reply_markup=markup)
        else:
            state_data = await state.get_data()
            contest_id = state_data['contest_id']
            time = await user_requests.add_user_to_contest(user_id, username, contest_id)

            video = await user_requests.get_videos('end')
            text = f'Отлично! Ты в игре 💚 Победителей объявим {time} в нашем Telegram-канале — не пропусти этот момент💫 Оставайся с нами 🌿'
            await bot.edit_message_media(media=InputMediaVideo(media=video, caption=text),
                                         chat_id=callback.message.chat.id,
                                         message_id=callback.message.message_id - 1)
            await callback.message.delete()

    except Exception as e:
        print(e)
        video = await user_requests.get_videos('steps')
        markup = await user_keyboard.check_subs_contest(f'https://t.me/{config.tg_bot.group_id}')
        text = ('3 шага для участия в конкурсе:\n'
                '🌸 Подпишись на наш Telegram-канал Herbal Harbour\n'
                '🌺 Вернись сюда и нажми «Готово!»')
        await bot.edit_message_media(media=InputMediaVideo(media=video),
                                     chat_id=callback.message.chat.id,
                                     message_id=callback.message.message_id - 1)
        await callback.message.edit_text(text=text, reply_markup=markup)
        await callback.answer()


@router.message(Command('photos'))
async def update_photos_ids(message: types.Message, bot: Bot):
    """
    Обновление id фотографий
    :param message:
    :param bot:
    :return:
    """
    logging.info('update_photos_ids')
    await message.answer('Начинаю обновлять фото')

    text_list = ['Омега-3\n\n'
                 '💊 Омега 3 ЭПК 660мг, ДГК 440мг\n\n'
                 '📝 Описание:\n'
                 'Поддерживает работу сердечно-сосудистой системы и способствует улучшению состояния кожи, волос, ногтей, а также суставов \n\n'
                 '🎯 Показания к применению:\n'
                 '• Высокий холестерин, проблемы с сердечно-сосудистой системой\n'
                 '• Мелкие морщинки и сухость кожи\n'
                 '• Ломкость ногтей и волос\n'
                 '• Низкий иммунитет\n'
                 '• Быстрая утомляемость\n'
                 '• Пониженная концентрация внимания и память\n'
                 '• При низкой работоспособности \n\n'
                 '📃 Состав:\n'
                 '• ПНЖК Омега-3 (60%), мг — 600\n'
                 '• ЭПК, мг — 660\n'
                 '• ДГК, мг — 440\n\n'
                 '📦 Форма выпуска: капсулы массой 1405мг\n'
                 '💊 Суточная доза: 2 капсулы\n'
                 '📋 Рекомендации: взрослым принимать 1 капсулу 2 раза в день во время или после еды. Детям старше 11 лет принимать по 1 капсуле 1 раз в день во время или после еды.\n'
                 '🌞 Время приема: Рекомендуется принимать в утреннее или дневное время',
            #####################################
                 'Магний B6\n\n'
                 '💊 Магния хелат бисглицинат с B6\n\n'
                 '📝 Описание:\n'
                 'Способствует укреплению нервной системы и нормализации сна\n\n'
                 '🎯 Показания к применению:\n'
                 '• Снятие эмоционального напряжения\n'
                 '• Нормальное функционирование сердечно-сосудистой системы\n'
                 '• Снятие мышечного напряжения\n'
                 '• Нормализация сна\n\n'
                 '📃 Состав:\n'
                 '• Магний бисглицинат, мг — 400\n'
                 '• Магний 20%, мг — 80\n'
                 '• Витамин B6, мг — 6\n\n'
                 '📦 Форма выпуска: капсулы массой 595мг\n'
                 '💊 Суточная доза: 1 капсула\n'
                 '📋 Рекомендации: взрослым принимать по 1 капсуле в день во время еды\n'
                 '🌛 Время приема: Рекомендуется принимать в вечернее или ночное время.',
            #######################################
                 'Железо\n\n'
                 '💊 Железо и витамин С\n\n'
                 '📝 Описание:\n'
                 'Способствует ускорению метаболизма и похудению\n\n'
                 '🎯 Показания к применению:\n'
                 '• Хроническая усталость\n'
                 '• Низкая работоспособность\n'
                 '• Ломкость ногтей и волос\n'
                 '• Раздражительность\n'
                 '• Ухудшение памяти и внимательности\n\n'
                 '📦 Форма выпуска: капсулы массой 585мг\n'
                 '💊 Суточная доза: 1 капсула\n'
                 '📋 Рекомендации: взрослым принимать по 1 капсуле 1 раз в день.\n'
                 '🌞 Время приема: Рекомендуется принимать в утреннее или дневное время',
            #######################################
                 'Коллаген в виде мармелада\n\n'
                 '💊 Рыбный коллаген с аминокислотным комплексом\n\n'
                 '🍎 Вкусы: Клубника\n\n'
                 '📝 Описание:\n'
                 'Способствует улучшению состояния кожи, волос, ногтей, а также суставов, восстановление и рост мышц\n\n'
                 '🎯 Показания к применению:\n'
                 '• Сухость и тусклость кожи\n'
                 '• Мелкие морщинки\n'
                 '• Ломкость ногтей и волос\n'
                 '• Высыпания на коже\n'
                 '• При физических нагрузках для быстрого восстановления\n'
                 '• Боль в суставах\n\n'
                 '📃 Состав:\n'
                 '• Коллаген рыбный, мг — 50\n'
                 '• Аминокислоты, г — 36,07\n'
                 '• и др.\n\n'
                 '📦 Форма выпуска: Мармеладные мишки\n'
                 '💊 Суточная доза: 2 мармеладки в день\n'
                 '📋 Рекомендации: взрослым принимать по 1 мармеладке 2 раза в день, независимо от приема пищи\n'
                 '🌞 Время приема: Рекомендуется принимать в утреннее или дневное время',
            ########################################\
                 'Мультивитамины мармеладные\n\n'
                 '💊 Мультивитамины\n'
                 '🍎 Вкусы: Цитрус\n\n'
                 '📝 Описание:\n'
                 'Укрепляет иммунную систему, поддерживает здоровье кожи и волос, повышает работоспособность организма\n\n'
                 '🎯 Показания к применению:\n'
                 '• Сухость и тусклость кожи\n'
                 '• Усталость\n'
                 '• Ломкость ногтей и волос\n'
                 '• Высыпания на коже\n'
                 '• При физических нагрузках для быстрого восстановления\n'
                 '• Низкий иммунитет и частые простуды\n\n'
                 '📃 Состав:\n'
                 '• Витамин C, мг — 10\n'
                 '• Витамин B1,B3,B6,B12, мг — 1\n'
                 '• и др.\n\n'
                 '📦 Форма выпуска: Мармеладные мишки\n'
                 '💊 Суточная доза: 2-4 мармеладки в день \n'
                 '📋 Рекомендации: взрослым принимать по 1-2 мармеладки 2 раза в день\n'
                 '🌞 Время приема: Рекомендуется принимать в утреннее или дневное время',
            ########################################
                 'Коллаген хондро\n\n'
                 '💊 Коллаген хондро 1 и 3 типа с глюкозамином и хондроитином\n'
                 '🍎 Вкусы: Лимон-лайм, Апельсин, Лесные ягоды\n\n'
                 '📝 Описание:\n'
                 'Способствует улучшению состояния кожи, волос, ногтей, а также суставов \n\n'
                 '🎯 Показания к применению:\n'
                 '• Сухость и тусклость кожи\n'
                 '• Ломкость ногтей и волос\n'
                 '• Высыпания на коже\n'
                 '• Быстрая утомляемость\n'
                 '• Проблемы со сном\n'
                 '• Боль в суставах\n\n'
                 '📃 Состав:\n'
                 '• Гидролизат коллагена, мг — 4800\n'
                 '• Витамин С, мг — 120\n'
                 '• и др.\n\n'
                 '📦 Форма выпуска: порошок массой 1800 мг\n'
                 '💊 Суточная доза: 1 порция (6г)\n'
                 '📋 Рекомендации: взрослым принимать 1 порцию в день, смешав с любым напитком 150-200мл\n'
                 '🌞 Время приема: Рекомендуется принимать в утреннее время',
            #############################################
                 'Цинк\n\n'
                 '💊 Пиколинат Цинка\n\n'
                 '📝 Описание:\n'
                 'Способствует укреплению иммунитета, улучшает состояние кожи и поддерживает здоровье сердца\n\n'
                 '🎯 Показания к применению:\n'
                 '• Низкий иммунитет, частые болезни\n'
                 '• Проблемы с сердечно-сосудистой системой\n'
                 '• Плохое пищеварение\n'
                 '• Долгое заживление ран и восстановление после травм\n'
                 '• Изменение зрения\n'
                 '• Проблемы с кожей и выпадение волос\n\n'
                 '📃 Состав:\n'
                 '• Пиколинат цинка, мг — 125\n'
                 '• Цинка 20%, мг — 25\n\n'
                 '📦 Форма выпуска: таблетки массой 300 мг\n'
                 '💊 Суточная доза: 1 таблетка\n'
                 '📋 Рекомендации: принимать взрослым по 1 таблетке 1 раз в день\n'
                 '🌞 Время приема:  Рекомендуется принимать в дневное время',
            #############################################
                 '5HTP\n\n'
                 '💊 Гидрокситриптофан / 5-HTP + Витамин C\n\n'
                 '📝 Описание:\n'
                 'Способствует улучшению настроения, эмоциональной устойчивости и хорошему здоровому сну\n\n'
                 '🎯 Показания к применению:\n'
                 '• Эмоциональная нестабильность\n'
                 '• Плохой сон\n'
                 '• Повышенная тревожность\n'
                 '• Высокий аппетит\n'
                 '• Частая головная боль и мигрень\n'
                 '• Плохая память и низкая концентрация\n\n'
                 '📦 Форма выпуска: капсулы массой 410мг\n'
                 '💊 Суточная доза: 1 капсула\n'
                 '📋 Рекомендации: принимать взрослым по 1 капсуле 1 раз в день во время еды\n'
                 '🌛 Время приема: Рекомендуется принимать в вечернее или ночное время'
            ]

    data = [
        FSInputFile('photos/colagen_hondro.png'),
        FSInputFile('photos/colagen_marm.png'),
        FSInputFile('photos/multibadd_marm.png'),
        FSInputFile('photos/omega_3.png'),
        FSInputFile('photos/magniy_b6.png'),
        FSInputFile('photos/cink.png'),
        FSInputFile('photos/iron.png'),
        FSInputFile('photos/5-htp.png'),
        FSInputFile('photos/hello_message.png')]

    ids_list = []
    for photo in data:
        send_photo = await bot.send_photo(chat_id=message.chat.id, photo=photo)
        photo_id = send_photo.photo[-1].file_id
        ids_list.append(photo_id)

    data_video = [
        FSInputFile('videos/hello_video.mp4'),
        FSInputFile('videos/faq_video.mp4'),
        FSInputFile('videos/steps_video.mp4'),
        FSInputFile('videos/end_video.mp4'),
        FSInputFile('videos/start_contest.mp4')
    ]

    ids_video_list = []
    for video in data_video:
        send_video = await bot.send_video(chat_id=message.chat.id, video=video)
        video_id = send_video.video.file_id
        ids_video_list.append(video_id)


    await admin_requests.update_videos(ids_video_list)
    await admin_requests.update_photos(ids_list, text_list)
    await message.answer('Фото обновлены!')


@router.message(F.photo)
async def get_photo_id(message: types.Message):
    photo_id = message.photo[-1].file_id
    logging.info(f' --- {photo_id} --- ')







