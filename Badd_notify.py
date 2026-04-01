import asyncio
import logging


from aiogram import Bot, Dispatcher
from aiogram.client.default import DefaultBotProperties
from aiogram.enums import ParseMode

from notify_admins import on_startup_notify
from database.models import async_main
from config_data.config_data import Config, load_config

from apscheduler.schedulers.asyncio import AsyncIOScheduler

from handlers import start_handler
from handlers.sheduler_handler import notify_func, contest_func, end_of_contest
from handlers.user_handlers import about_us_handler, health_service_handler, buy_handler, notify_handler, join_to_event_handler
from handlers.admin_handlers import create_contest_handler, my_contests_handler, newslatter_handler

# Инициализируем logger
logger = logging.getLogger(__name__)


# Функция конфигурирования и запуска бота
async def main():
    # Конфигурируем логирование
    logging.basicConfig(
        level=logging.INFO,

        filename="py_log.log",
        filemode='w',
        format='%(filename)s:%(lineno)d #%(levelname)-8s '
               '[%(asctime)s] - %(name)s - %(message)s')

    # Выводим в консоль информацию о начале запуска бота
    logger.info('Starting bot')

    # Загружаем конфиг в переменную config
    config: Config = load_config()

    # Инициализируем бот и диспетчер
    bot = Bot(token=config.tg_bot.token, default=DefaultBotProperties(parse_mode=ParseMode.HTML))
    dp = Dispatcher()

    sheduler = AsyncIOScheduler(timezone='Europe/Moscow')
    sheduler.add_job(notify_func, 'cron', minute='*', args=(bot,))
    sheduler.add_job(contest_func, 'cron', minute='*', args=(bot,))
    sheduler.add_job(end_of_contest, 'cron', minute='*', args=(bot,))
    sheduler.start()

    #Старт
    dp.include_router(start_handler.router)

    #Пользователь
    dp.include_router(join_to_event_handler.router)
    dp.include_router(about_us_handler.router)
    dp.include_router(health_service_handler.router)
    dp.include_router(buy_handler.router)
    dp.include_router(notify_handler.router)

    #Админ
    dp.include_router(my_contests_handler.router)
    dp.include_router(newslatter_handler.router)
    dp.include_router(create_contest_handler.router)

    await on_startup_notify(bot=bot)
    await async_main()


    await bot.delete_webhook(drop_pending_updates=True)
    await dp.start_polling(bot)


if __name__ == '__main__':
    asyncio.run(main())
