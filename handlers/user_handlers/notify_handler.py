from aiogram import Bot, types, Router, F
from aiogram.fsm.context import FSMContext
from aiogram.fsm.state import default_state, StatesGroup, State
from aiogram.filters import StateFilter, or_f
from aiogram.types import InputMediaPhoto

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


@router.message(F.text == '📅 Начать прием витаминов')
async def start_notify(message: types.Message, state: FSMContext):
    """
    Настройка напоминалки
    :param message:
    :param state:
    :return:
    """
    logging.info('start_notify')
    text = ('📅 Выберите витамины для настройки напоминаний\n\n'
            'Какой продукт вы планируете принимать?')
    markup = await user_keyboard.badd_buttons(False)
    await state.clear()
    await message.answer(text, reply_markup=markup)


@router.callback_query(F.data == 'back-to-budds_notify')
async def back_to_budds(callback: types.CallbackQuery):
    """
    Назад к выбору бадда
    :param callback:
    :return:
    """
    logging.info('back_to_budds')
    text = ('📅 Выберите витамины для настройки напоминаний\n\n'
           'Какой продукт вы планируете принимать?')
    markup = await user_keyboard.badd_buttons(False)
    await callback.message.delete()
    await callback.message.answer(text, reply_markup=markup)


@router.callback_query(F.data.startswith('badd-notify_'))
async def select_budd(callback: types.CallbackQuery):
    """
    Выбор бада
    :param callback:
    :return:
    """
    logging.info('select_budd')
    user_id = int(callback.from_user.id)
    badd_name = str(callback.data).split('_')[1]
    photo, caption = await user_requests.get_badd_photo(badd_name)

    check = await user_requests.check_notify(user_id, badds_dict[badd_name])
    markup = await user_keyboard.notify_budds(badd_name, check)

    await callback.message.delete()
    await callback.message.answer_photo(photo=photo, reply_markup=markup, caption=caption)


@router.callback_query(F.data.startswith('cancel-notify_'))
async def cancel_notify(callback: types.CallbackQuery):
    """
    Отмена напоминания
    :param callback:
    :return:
    """
    logging.info('cancel_notify')
    user_id = int(callback.from_user.id)
    badd_name = str(callback.data).split('_')[1]
    await user_requests.delete_notify(user_id, badds_dict[badd_name])
    await callback.message.delete()
    await callback.message.answer(f'❌ Напоминание отменено!\n\n'
                                  f'💊 Продукт: {badds_dict[badd_name]}\n\n'
                                  f'Напоминание о приеме данного БАДа больше не будет отправляться.')



@router.callback_query(or_f(F.data.startswith('start-notify_'), F.data.startswith('start-notify-buy_')))
async def select_to_notify(callback: types.CallbackQuery, state: FSMContext):
    """
    Выбор продукта для уведомлений
    :param callback:
    :param state:
    :return:
    """
    logging.info('select_to_notify')
    badd_name = str(callback.data).split('_')[1]
    text = (f'🌍 Настройка напоминаний для {badds_dict[badd_name]}\n\n'
            f'Сначала выберите ваш часовой пояс, чтобы напоминания приходили в правильное время:')
    if callback.data.startswith('start-notify_'):
        markup = await user_keyboard.time_format_buttons(badd_name, 'badd-notify_')
        await state.update_data(type='notify')
    else:
        markup = await user_keyboard.time_format_buttons(badd_name, 'buy-badd_')
        await state.update_data(type='buy')
    await state.update_data(badd_name=badd_name)
    await callback.message.delete()
    await callback.message.answer(text, reply_markup=markup)


@router.callback_query(F.data.startswith('UTC+'))
async def select_time(callback: types.CallbackQuery, state: FSMContext):
    """
    Выбор времени приема
    :param callback:
    :param state:
    :return:
    """
    logging.info('select_time')
    utc = int(str(callback.data).split('+')[1])
    await state.update_data(utc=utc)

    state_data = await state.get_data()
    badd_name = badds_dict[state_data['badd_name']]
    type_ = state_data['type']
    text = f'⏰ Настройка напоминаний для {badd_name}\n\n'
    if badd_name == 'Омега-3':
        text += ('📋 Рекомендации: взрослым принимать 1 капсулу 2 раза в день во время или после еды. Детям старше 11 лет принимать по 1 капсуле 1 раз в день во время или после еды.\n'
                 '🌞 Время приема: Рекомендуется принимать в утреннее или дневное время\n')
    if badd_name == 'Магний-b6':
        text += ('📋 Рекомендации: взрослым принимать по 1-2 капсуле в день во время еды.\n'
                 '🌛 Время приема: Рекомендуется принимать в вечернее или ночное время.\n')
    if badd_name == 'Барберин':
        text += ('📋 Рекомендации: взрослым принимать по 1 капсуле 2 раза в день.\n'
                 '🌞 Время приема: Рекомендуется принимать в утреннее или дневное время\n')
    if badd_name == 'Железо':
        text += ('📋 Рекомендации: взрослым принимать по 1 капсуле 1 раз в день.\n'
                 '🌞 Время приема: Рекомендуется принимать в утреннее или дневное время\n')
    if badd_name == 'Коллаген в виде мармелада':
        text += ('📋 Рекомендации: взрослым принимать 2-3 мармеладки в день, независимо от приема пищи\n'
                 '🌞 Время приема: Рекомендуется принимать в утреннее или дневное время\n')
    if badd_name == 'Мультивитамины мармеладные':
        text += ('📋 Рекомендации: взрослым принимать 1-2 мармеладки в день, независимо от приема пищи\n'
                 '🌞 Время приема: Рекомендуется принимать в утреннее или дневное время\n')
    if badd_name == 'Коллаген хондро':
        text += ('📋 Рекомендации: взрослым принимать 1 порцию в день, смешав с любым напитком 150-200мл\n'
                 '🌞 Время приема: Рекомендуется принимать в утреннее время\n')

    text += (f'\n🌎 Часовой пояс (UTC+{utc})\n\n'
             f'* Теперь выберите удобное время для ежедневного напоминания:')

    markup = await user_keyboard.select_time(state_data['badd_name'], type_)
    await callback.message.edit_text(text, reply_markup=markup)


@router.callback_query(F.data.startswith('select-notif_'))
async def end_of_notify(callback: types.CallbackQuery, state: FSMContext):
    """
    Выбор времени или запрос другого
    :param callback:
    :param state:
    :return:
    """
    logging.info('end_of_notify')
    time = str(callback.data).split('_')[1]
    if time == 'другое':
        state_data = await state.get_data()
        markup = await user_keyboard.back_button(state_data['utc'])
        await callback.message.edit_text('⏰ Введите время в формате ЧЧ:ММ (например, 09:30)\n'
                                         '⏰ Если приемов несколько, то нужно писать время через пробел (например, 9:30 14:00 20:00)\n\n'
                                         'Важно: время должно быть в 24-часовом формате.',
                                         reply_markup=markup)
        await state.set_state(FsmTime.get_time)

    else:
        state_data = await state.get_data()
        utc = state_data['utc']

        hours = int(str(time.split(':')[0]))
        minutes_str = time.split(':')[1]

        new_hour = hours - utc + 3
        if new_hour > 24:
            new_hour = new_hour - 24
        elif new_hour < 0:
            new_hour = new_hour + 24
        new_time = f'{new_hour}:{minutes_str}'

        user_id = int(callback.from_user.id)
        badd_name = badds_dict[state_data['badd_name']]

        text = (f'✅ Напоминание настроено!\n\n'
                f'💊 Продукт: {badd_name}\n'
                f'⏰ Время: {time}\n'
                f'🌍 Часовой пояс: (UTC+{utc + 2})\n\n'
                f'Каждый день в это время я буду напоминать вам о приеме БАДа.\n\n'
                f'Удачного оздоровления! 🌟')

        await user_requests.add_new_notify(user_id, new_time, badd_name)
        await callback.message.edit_text(text)
        await state.clear()
        await state.set_state(default_state)


@router.message(StateFilter(FsmTime.get_time))
async def get_time(message: types.Message, state: FSMContext):
    """
    Получение времени
    :param message:
    :param state:
    :return:
    """
    logging.info('get_time')
    time_all = str(message.text).split(' ')
    user_id = int(message.from_user.id)

    state_data = await state.get_data()
    cnt = 0
    for time in time_all:
        try:
            hours = int(time.split(':')[0])
            minutes = int(time.split(':')[1])
            minutes_str = time.split(':')[1]

            if 0 <= hours <= 23:
                if 0<= minutes <= 59:
                    utc = state_data['utc']
                    new_hour = hours - utc + 3
                    if new_hour > 24:
                        new_hour = new_hour - 24
                    elif new_hour < 0:
                        new_hour = new_hour + 24

                    new_time = f'{new_hour}:{minutes_str}'
                    badd_name = badds_dict[state_data['badd_name']]

                    await user_requests.add_new_notify(user_id, new_time, badd_name)
                    cnt += 1

                else:
                    await message.answer(f'Введено некорректное кол-во минут ({time}), попробуйте еще раз')
                    break
            else:
                await message.answer(f'Введен некорректный формат часа ({time}), попробуйте еше раз')
                break
        except Exception as e:
            logging.info(f'Ошибка времени: {e}')
            markup = await user_keyboard.back_button(state_data['utc'])
            await message.answer('Введен некорректный формат времени, попробуйте еще раз',
                                 reply_markup=markup)
            break

        if cnt == len(time_all):
            text = (f'✅ Напоминание настроено!\n\n'
                    f'💊 Продукт: {badd_name}\n'
                    f'⏰ Время: {time}\n'
                    f'🌍 Часовой пояс: (UTC+{utc + 2})\n\n'
                    f'Каждый день в это время я буду напоминать вам о приеме БАДа.\n\n'
                    f'Удачного оздоровления! 🌟\n\n'
                    f'❌ Чтобы отменить напоминание перейдите обратно в раздел "начать прием витаминов" и выберите текущий продукт повторно, затем - отменить напоминание')

            await message.answer(text)










