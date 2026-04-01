from aiogram import types


async def post_button(text: str, url: str):
    markup = types.InlineKeyboardMarkup(inline_keyboard=[])
    btn = types.InlineKeyboardButton(text=text, url=url)
    markup.inline_keyboard.append([btn])
    return markup