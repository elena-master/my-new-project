from aiogram import Bot, types, Router, F
from aiogram.fsm.context import FSMContext

import logging
from config_data.config_data import Config, load_config
from keyboard import admin_keyboard, user_keyboard
from database.requests import admin_requests, user_requests


config: Config = load_config()
router = Router()


@router.message(F.text == 'ℹ️ О нас')
async def about_us_message(message: types.Message, state: FSMContext):
    """
    Информация о нас
    :param message:
    :param state:
    :return:
    """
    logging.info('about_us_message')
    text = """💚 О компании Herbal Harbour
Российский бренд качественных БАДов, основанный в 2022 году. 
В цифрах:
• 98 300+ всего продано товаров
• 5 200 постоянных клиентов
• Доставка по всей России
• 4,9 средний рейтинг на наши Бады

🌿 Мы специализируемся на производстве натуральных, качественных БАДов для поддержания здоровья и активного образа жизни

🌿 Наша миссия:
В современном мире забота о здоровье выходит на первый план. В Herbal Harbour мы хотим стать вашим надежным партнером на пути к гармонии с природой и собственным телом.

Наша цель — быть полезным помощником для каждой семьи. Мы создаем продукцию, чтобы вы и ваши близкие могли дарить друг другу здоровье легко и с удовольствием

✅ Наши принципы:
• Европейский подход к разработке рецептур
• Высочайшие стандарты производства (GMP, ISO, НАССР, ХАЛЯЛЬ, ЧЕСТНЫЙ ЗНАК)
• Умные дозировки (максимум действующего вещества при минимуме капсул в день)
• Чистейшее сырье (работаем только с проверенными поставщиками по всему миру)
• Премиальная упаковка (дизайн+ надежная защита при транспортировке)

💚 Присоединяйтесь к Herbal Harbour сегодня и начните свой путь к здоровью и благополучию 💚"""
    markup = await user_keyboard.about_us_buttons()
    await state.clear()
    await message.answer(text, reply_markup=markup)