from aiogram import types


async def  main_buttons():
    markup = types.ReplyKeyboardMarkup(keyboard=[], resize_keyboard=True)
    btn_0 = types.KeyboardButton(text='🎁 Участвовать в конкурсе')
    btn_1 = types.KeyboardButton(text='📅 Начать прием витаминов')
    btn_2 = types.KeyboardButton(text='🛒 Купить')
    btn_3 = types.KeyboardButton(text='📞 Служба заботы')
    btn_4 = types.KeyboardButton(text='ℹ️ О нас')
    markup.keyboard.append([btn_0])
    markup.keyboard.append([btn_1, btn_2])
    markup.keyboard.append([btn_3, btn_4])
    return markup


async def confirm_button(is_qr: bool):
    markup = types.InlineKeyboardMarkup(inline_keyboard=[])
    if is_qr:
        btn = types.InlineKeyboardButton(text='Подтвердить ✅', callback_data='confirm-user_yes-qr')
    else:
        btn = types.InlineKeyboardButton(text='Подтвердить ✅', callback_data='confirm-user_no-qr')
    markup.inline_keyboard.append([btn])
    return markup


async def confirm_subs_button(is_qr: bool):
    markup = types.InlineKeyboardMarkup(inline_keyboard=[])
    if is_qr:
        btn = types.InlineKeyboardButton(text='Проверить ✅', callback_data='confirm-user_yes-qr')
    else:
        btn = types.InlineKeyboardButton(text='Проверить ✅', callback_data='confirm-user_no-qr')
    markup.inline_keyboard.append([btn])
    return markup


async def confirm_button_event(name: str):
    markup = types.InlineKeyboardMarkup(inline_keyboard=[])
    btn = types.InlineKeyboardButton(text='Подтвердить ✅', callback_data=f'confirm-user_yes-event_{name}')
    markup.inline_keyboard.append([btn])
    return markup


async def confirm_button_event_sub(name: str):
    markup = types.InlineKeyboardMarkup(inline_keyboard=[])
    btn = types.InlineKeyboardButton(text='Проверить ✅', callback_data=f'confirm-user_yes-event_{name}')
    markup.inline_keyboard.append([btn])
    return markup


async def about_us_buttons():
    markup = types.InlineKeyboardMarkup(inline_keyboard=[])
    btn_site = types.InlineKeyboardButton(text='🌐 Сайт', url='https://herbalharbour.ru')
    btn_support = types.InlineKeyboardButton(text='📱 Поддержка', url='https://t.me/herbalharbour_bot')
    markup.inline_keyboard.append([btn_site])
    markup.inline_keyboard.append([btn_support])
    return markup


async def health_service():
    markup = types.InlineKeyboardMarkup(inline_keyboard=[])
    btn = types.InlineKeyboardButton(text='📱 Связаться с нами', url='https://t.me/herbalharbour_bot')
    markup.inline_keyboard.append([btn])
    return markup


async def badd_buttons(buy_or_no: bool):
    callback_prefix = None
    if buy_or_no:
        callback_prefix = 'buy-badd'
    else:
        callback_prefix = 'badd-notify'

    markup = types.InlineKeyboardMarkup(inline_keyboard=[])
    btn_1 = types.InlineKeyboardButton(text='🦴 Коллаген хондро',callback_data=f'{callback_prefix}_calogen-hondro')
    btn_2 = types.InlineKeyboardButton(text='🧸 Коллаген в виде мармелада',callback_data=f'{callback_prefix}_colagen-marm')
    btn_3 = types.InlineKeyboardButton(text='🧸 Мультивитамин мармелад',callback_data=f'{callback_prefix}_multi-badd')
    btn_4 = types.InlineKeyboardButton(text='🐠 Омега-3',callback_data=f'{callback_prefix}_omega')
    btn_5 = types.InlineKeyboardButton(text='💤 Магний B6',callback_data=f'{callback_prefix}_magniy-b6')
    btn_6 = types.InlineKeyboardButton(text='💊 Цинк',callback_data=f'{callback_prefix}_cink')
    btn_7 = types.InlineKeyboardButton(text='💪🏼 Железо + С (Скоро в продаже)',callback_data=f'{callback_prefix}_iron')
    btn_8 = types.InlineKeyboardButton(text='🧘🏼‍♀️ 5-htp',callback_data=f'{callback_prefix}_5-htp')
    markup.inline_keyboard.append([btn_1])
    markup.inline_keyboard.append([btn_2])
    markup.inline_keyboard.append([btn_3])
    markup.inline_keyboard.append([btn_4])
    markup.inline_keyboard.append([btn_5])
    markup.inline_keyboard.append([btn_6])
    markup.inline_keyboard.append([btn_7])
    markup.inline_keyboard.append([btn_8])

    return markup


async def buy_badd(name: str, flag: bool):
    badd_url_ozon = None
    badd_url_wb = None
    match name:
        case 'calogen-hondro':
            badd_url_wb = 'https://www.wildberries.ru/catalog/314944616/detail.aspx?targetUrl=GP'
            badd_url_ozon = 'www.ozon.ru/product/1836954095'
        case 'colagen-marm':
            badd_url_wb = 'https://www.wildberries.ru/catalog/415289180/detail.aspx?targetUrl=GP'
            badd_url_ozon = 'www.ozon.ru/product/2127506827'
        case 'multi-badd':
            badd_url_wb = 'https://www.wildberries.ru/catalog/432791594/detail.aspx?targetUrl=GP'
            badd_url_ozon = 'www.ozon.ru/product/2214570862/?sh=1vYW7LKIhg'
        case 'omega':
            badd_url_wb = 'https://www.wildberries.ru/catalog/551585251/detail.aspx?targetUrl=GP'
            badd_url_ozon = 'www.ozon.ru/product/2926591412/?sh=1vYW7EcBbQ'
        case 'magniy-b6':
            badd_url_wb = 'https://www.wildberries.ru/catalog/558473925/detail.aspx?targetUrl=GP'
            badd_url_ozon = 'www.ozon.ru/product/2926598493'
        case 'cink':
            badd_url_wb = 'https://www.wildberries.ru/catalog/552713745/detail.aspx?targetUrl=GP'
            badd_url_ozon = 'https://www.ozon.ru/product/2929212683/?sh=1vYW7LKIhg'
        case 'iron':
            badd_url_wb = 'https://www.wildberries.ru/catalog/551586039/detail.aspx?targetUrl=GP'
            badd_url_ozon = 'www.ozon.ru/product/2926598493'
        case '5-htp':
            badd_url_wb = 'https://www.wildberries.ru/catalog/552712315/detail.aspx?targetUrl=GP'
            badd_url_ozon = 'www.ozon.ru/product/1836954095'


    markup = types.InlineKeyboardMarkup(inline_keyboard=[])

    if flag:
        btn_notify = types.InlineKeyboardButton(text='❌ Отменить напоминание', callback_data=f'cancel-notify_{name}')
    else:
        btn_notify = types.InlineKeyboardButton(text='📅 Настроить напоминание', callback_data=f'start-notify-buy_{name}')

    btn_buy_wb = types.InlineKeyboardButton(text='🟣 Купить на wb', url=badd_url_wb)
    btn_buy_ozon = types.InlineKeyboardButton(text='🔵 Купить на озон', url=badd_url_ozon)
    btn_back = types.InlineKeyboardButton(text='⬅️ Назад к продуктам', callback_data='back-to-budds_buy')
    markup.inline_keyboard.append([btn_notify])
    markup.inline_keyboard.append([btn_buy_wb])
    markup.inline_keyboard.append([btn_buy_ozon])
    markup.inline_keyboard.append([btn_back])
    return markup


async def notify_budds(name: str, flag: bool):
    markup = types.InlineKeyboardMarkup(inline_keyboard=[])
    if flag:
        btn_notify = types.InlineKeyboardButton(text='❌ Отменить напоминание', callback_data=f'cancel-notify_{name}')
    else:
        btn_notify = types.InlineKeyboardButton(text='📅 Настроить напоминание', callback_data=f'start-notify_{name}')
    btn_back = types.InlineKeyboardButton(text='⬅️ Назад к продуктам', callback_data='back-to-budds_notify')
    markup.inline_keyboard.append([btn_notify])
    markup.inline_keyboard.append([btn_back])
    return markup


async def time_format_buttons(name: str, back_callback: str):
    markup = types.InlineKeyboardMarkup(inline_keyboard=[])
    btn_1 = types.InlineKeyboardButton(text='🇷🇺 Калининградское время (UTC+2)', callback_data='UTC+2')
    btn_2 = types.InlineKeyboardButton(text='🇷🇺 Московское время (UTC+3)', callback_data='UTC+3')
    btn_3 = types.InlineKeyboardButton(text='🇷🇺 Самарское время (UTC+4)', callback_data='UTC+4')
    btn_4 = types.InlineKeyboardButton(text='🇷🇺 Екатеринбургское время (UTC+5)', callback_data='UTC+5')
    btn_5 = types.InlineKeyboardButton(text='🇷🇺 Омское время (UTC+6)', callback_data='UTC+6')
    btn_6 = types.InlineKeyboardButton(text='🇷🇺 Красноярское время (UTC+7)', callback_data='UTC+7')
    btn_7 = types.InlineKeyboardButton(text='🇷🇺 Иркутское время (UTC+8)', callback_data='UTC+8')
    btn_8 = types.InlineKeyboardButton(text='🇷🇺 Якутское время (UTC+9)', callback_data='UTC+9')
    btn_9 = types.InlineKeyboardButton(text='🇷🇺 Владивостокское время (UTC+10)', callback_data='UTC+10')
    btn_10 = types.InlineKeyboardButton(text='🇷🇺 Магаданское время (UTC+11)', callback_data='UTC+11')
    btn_11 = types.InlineKeyboardButton(text='🇷🇺 Камчатское время (UTC+12)', callback_data='UTC+12')
    btn_back = types.InlineKeyboardButton(text='⬅️ Назад', callback_data=f'{back_callback}{name}')
    markup.inline_keyboard.append([btn_1])
    markup.inline_keyboard.append([btn_2])
    markup.inline_keyboard.append([btn_3])
    markup.inline_keyboard.append([btn_4])
    markup.inline_keyboard.append([btn_5])
    markup.inline_keyboard.append([btn_6])
    markup.inline_keyboard.append([btn_7])
    markup.inline_keyboard.append([btn_8])
    markup.inline_keyboard.append([btn_9])
    markup.inline_keyboard.append([btn_10])
    markup.inline_keyboard.append([btn_11])
    markup.inline_keyboard.append([btn_back])
    return markup


async def select_time(name: str, type_: str):
    markup = types.InlineKeyboardMarkup(inline_keyboard=[])
    btn_8 = types.InlineKeyboardButton(text='8:00', callback_data='select-notif_8:00')
    btn_12 = types.InlineKeyboardButton(text='12:00', callback_data='select-notif_12:00')
    markup.inline_keyboard.append([btn_8, btn_12])
    btn_18 = types.InlineKeyboardButton(text='18:00', callback_data='select-notif_18:00')
    btn_21 = types.InlineKeyboardButton(text='21:00', callback_data='select-notif_21:00')
    markup.inline_keyboard.append([btn_18, btn_21])
    btn_another = types.InlineKeyboardButton(text='Другое время (несколько раз в день)', callback_data='select-notif_другое')
    if type_ == 'notify':
        btn_back = types.InlineKeyboardButton(text='⬅️ Назад', callback_data=f'start-notify_{name}')
    else:
        btn_back = types.InlineKeyboardButton(text='⬅️ Назад', callback_data=f'start-notify-buy_{name}')
    markup.inline_keyboard.append([btn_another])
    markup.inline_keyboard.append([btn_back])
    return markup


async def back_button(utc: int):
    markup = types.InlineKeyboardMarkup(inline_keyboard=[])
    btn = types.InlineKeyboardButton(text='⬅️ Назад', callback_data=f'UTC+{utc}')
    markup.inline_keyboard.append([btn])
    return markup


async def back_to_contest_button():
    markup = types.InlineKeyboardMarkup(inline_keyboard=[])
    btn = types.InlineKeyboardButton(text='⬅️ Назад', callback_data=f'BACK-to-hello-contest')
    markup.inline_keyboard.append([btn])
    return markup


async def contest_buttons():
    markup = types.InlineKeyboardMarkup(inline_keyboard=[])
    btn_1 = types.InlineKeyboardButton(text='Хочу участвовать в конкурсе', callback_data='want-to-contest')
    btn_2 = types.InlineKeyboardButton(text='Хочу узнать больше о конкурсе', callback_data='about-contest')
    markup.inline_keyboard.append([btn_1])
    markup.inline_keyboard.append([btn_2])
    return markup


async def check_subs_contest(url: str):
    markup = types.InlineKeyboardMarkup(inline_keyboard=[])
    btn_1 = types.InlineKeyboardButton(text='Подписаться на канал', url=url)
    btn_2 = types.InlineKeyboardButton(text='Готово!', callback_data='want-to-contest')
    markup.inline_keyboard.append([btn_1])
    markup.inline_keyboard.append([btn_2])
    return markup


async def join_to_event_button(url: str):
    markup = types.InlineKeyboardMarkup(inline_keyboard=[])
    btn = types.InlineKeyboardButton(text='Перейти ➡️️', url=url)
    markup.inline_keyboard.append([btn])
    return markup


