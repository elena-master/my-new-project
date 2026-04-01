from aiogram import types


async def main_buttons():
    markup = types.ReplyKeyboardMarkup(keyboard=[], resize_keyboard=True)
    btn_1 = types.KeyboardButton(text='Создать рассылку 📄')
    btn_2 = types.KeyboardButton(text='Мои конкурсы 📋')
    btn_3 = types.KeyboardButton(text='Создать конкурс 🎁')
    markup.keyboard.append([btn_1])
    markup.keyboard.append([btn_2])
    markup.keyboard.append([btn_3])
    return markup


async def select_contest_type():
    markup = types.InlineKeyboardMarkup(inline_keyboard=[])
    btn_1 = types.InlineKeyboardButton(text='Не опубликованные', callback_data='select-type-contest_dont-pub')
    btn_2 = types.InlineKeyboardButton(text='Активные', callback_data='select-type-contest_active')
    btn_3 = types.InlineKeyboardButton(text='Архив', callback_data='select-type-contest_archive')
    markup.inline_keyboard.append([btn_1])
    markup.inline_keyboard.append([btn_2])
    markup.inline_keyboard.append([btn_3])
    return markup


async def media_buttons():
    markup = types.InlineKeyboardMarkup(inline_keyboard=[])
    btn_1 = types.InlineKeyboardButton(text='Без фото/видео', callback_data='scip-photos')
    btn_2 = types.InlineKeyboardButton(text='⬅️ Назад', callback_data='back-to-create-post_main-text')
    markup.inline_keyboard.append([btn_1])
    markup.inline_keyboard.append([btn_2])
    return markup


async def media_buttons_newslatter(callback: str):
    markup = types.InlineKeyboardMarkup(inline_keyboard=[])
    btn_1 = types.InlineKeyboardButton(text='Без фото/видео', callback_data='scip-photos-newslatter')
    btn_2 = types.InlineKeyboardButton(text='⬅️ Назад', callback_data=callback)
    markup.inline_keyboard.append([btn_1])
    markup.inline_keyboard.append([btn_2])
    return markup


async def back_button(callback_prefix: str):
    markup = types.InlineKeyboardMarkup(inline_keyboard=[])
    btn = types.InlineKeyboardButton(text='⬅️ Назад', callback_data=f'back-to-create-post_{callback_prefix}')
    markup.inline_keyboard.append([btn])
    return markup


async def back_button_redact(callback: str):
    markup = types.InlineKeyboardMarkup(inline_keyboard=[])
    btn = types.InlineKeyboardButton(text='⬅️ Назад', callback_data=callback)
    markup.inline_keyboard.append([btn])
    return markup


async def next_button():
    markup = types.InlineKeyboardMarkup(inline_keyboard=[])
    btn = types.InlineKeyboardButton(text='Далее', callback_data=f'confirm-photo')
    markup.inline_keyboard.append([btn])
    return markup


async def redact_photo():
    markup = types.InlineKeyboardMarkup(inline_keyboard=[])
    btn = types.InlineKeyboardButton(text='Далее', callback_data=f'confirm-photo-redact')
    markup.inline_keyboard.append([btn])
    return markup


async def confirm_photo():
    markup = types.InlineKeyboardMarkup(inline_keyboard=[])
    btn = types.InlineKeyboardButton(text='Далее', callback_data=f'confirm-photo-newslatter')
    markup.inline_keyboard.append([btn])
    return markup


async def demo_button(text: str):
    markup = types.InlineKeyboardMarkup(inline_keyboard=[])
    btn = types.InlineKeyboardButton(text=text, callback_data='---')
    markup.inline_keyboard.append([btn])
    return markup


async def settings_buttons():
    markup = types.InlineKeyboardMarkup(inline_keyboard=[])
    btn_redact = types.InlineKeyboardButton(text='Редактировать', callback_data='redact-post-pre')
    btn_end = types.InlineKeyboardButton(text='Завершить', callback_data='end-of-create-post')
    markup.inline_keyboard.append([btn_redact])
    markup.inline_keyboard.append([btn_end])
    return markup


async def redact_post():
    markup = types.InlineKeyboardMarkup(inline_keyboard=[])
    btn_1 = types.InlineKeyboardButton(text='Текст поста', callback_data='select-redact_main-text')
    btn_2 = types.InlineKeyboardButton(text='Текст для подведения итогов', callback_data='select-redact_end-text')
    btn_3 = types.InlineKeyboardButton(text='Текст для кнопки', callback_data='select-redact_button-text')
    btn_4 = types.InlineKeyboardButton(text='Дату публикации', callback_data='select-redact_time-of-post')
    btn_5 = types.InlineKeyboardButton(text='Дату подведения итогов', callback_data='select-redact_time-of-end')
    btn_6 = types.InlineKeyboardButton(text='Фото/видео', callback_data='select-redact_photo')
    btn_7 = types.InlineKeyboardButton(text='Кол-во победителей', callback_data='select-redact_winners-cnt')
    btn_8 = types.InlineKeyboardButton(text='Краткое описание', callback_data='select-redact_short-name')
    btn_9 = types.InlineKeyboardButton(text='⬅️ Назад', callback_data='back-to-select-redact')
    markup.inline_keyboard.append([btn_1])
    markup.inline_keyboard.append([btn_2])
    markup.inline_keyboard.append([btn_3])
    markup.inline_keyboard.append([btn_4])
    markup.inline_keyboard.append([btn_5])
    markup.inline_keyboard.append([btn_6])
    markup.inline_keyboard.append([btn_7])
    markup.inline_keyboard.append([btn_8])
    markup.inline_keyboard.append([btn_9])
    return markup


async def contests_buttons(data: list, page: int):
    item_cnt = 5  # Кол-во объектов в одном блоке

    if (page < len(data) / item_cnt) and page >= 0:  # Проверка, что страница не последняя

        if len(data) % item_cnt > 0:  # Кол-во страниц
            all_pages = int(len(data) / item_cnt) + 1
        else:
            all_pages = int(len(data) / item_cnt)

        markup = types.InlineKeyboardMarkup(inline_keyboard=[])
        if len(data) <= item_cnt:
            for obj in data:
                btn = types.InlineKeyboardButton(text=obj, callback_data=f'select-contest_{data.index(obj)}')
                markup.inline_keyboard.append([btn])

        else:
            for obj in data[item_cnt * page: (item_cnt * page) + item_cnt]:
                btn = types.InlineKeyboardButton(text=obj, callback_data=f'select-contest_{data.index(obj)}')
                markup.inline_keyboard.append([btn])

            btn_back = types.InlineKeyboardButton(text='<<<', callback_data=f'pagination-contests_{page - 1}')
            btn_page = types.InlineKeyboardButton(text=f'Стр. {page + 1}/{all_pages}', callback_data=f'---')
            btn_forward = types.InlineKeyboardButton(text='>>>', callback_data=f'pagination-contests_{page + 1}')
            markup.inline_keyboard.append([btn_back, btn_page, btn_forward])

        btn_back_main = types.InlineKeyboardButton(text='Назад ⬅️', callback_data='back-to-select-type')
        markup.inline_keyboard.append([btn_back_main])

        return markup

    else:
        return None


async def contest_menu(is_active: bool, is_posted: bool, index: int):
    markup = types.InlineKeyboardMarkup(inline_keyboard=[])
    btn_delete = types.InlineKeyboardButton(text='Удалить конкурс', callback_data=f'delete-contest_{index}')
    markup.inline_keyboard.append([btn_delete])

    if not is_active:
        btn_winners = types.InlineKeyboardButton(text='Победители', callback_data=f'winners_{index}')
        markup.inline_keyboard.append([btn_winners])

    if is_posted and is_active:
        btn_users = types.InlineKeyboardButton(text='Участники', callback_data=f'joiners_{index}')
        markup.inline_keyboard.append([btn_users])



    btn_back = types.InlineKeyboardButton(text='⬅️ Назад', callback_data='pagination-contests_0')
    markup.inline_keyboard.append([btn_back])
    return markup


async def confirm_or_no_delete(name: str):
    markup = types.InlineKeyboardMarkup(inline_keyboard=[])
    btn_no = types.InlineKeyboardButton(text='Нет', callback_data=f'cancel-delete_{name}')
    btn_yes = types.InlineKeyboardButton(text='Да', callback_data=f'confirm-delete_{name}')
    markup.inline_keyboard.append([btn_yes, btn_no])
    return markup


async def newslatter_keyboard():
    markup = types.InlineKeyboardMarkup(inline_keyboard=[])
    btn_all = types.InlineKeyboardButton(text='Всем пользователям', callback_data='sel-typ_all')
    btn_users = types.InlineKeyboardButton(text='Участникам конкурса', callback_data='newslatter-type_select')
    markup.inline_keyboard.append([btn_all])
    markup.inline_keyboard.append([btn_users])
    return markup


async def newslatter_type(data: list):
    markup = types.InlineKeyboardMarkup(inline_keyboard=[])
    for elem in data:
        btn = types.InlineKeyboardButton(text=elem, callback_data=f'sel-typ_{elem}')
        markup.inline_keyboard.append([btn])

    btn_back = types.InlineKeyboardButton(text='⬅️ Назад', callback_data='back-to-select-type')
    markup.inline_keyboard.append([btn_back])
    return markup


async def newslatter_buttons():
    markup = types.InlineKeyboardMarkup(inline_keyboard=[])
    btn_1 = types.InlineKeyboardButton(text='Отменить', callback_data='send-button_no')
    btn_2 = types.InlineKeyboardButton(text='Отправить', callback_data='send-button_yes')
    markup.inline_keyboard.append([btn_2])
    markup.inline_keyboard.append([btn_1])
    return markup

































