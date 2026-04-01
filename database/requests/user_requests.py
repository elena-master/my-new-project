from database.models import async_session, Users, Photos, Notify, UserContest, Contests, Videos
from sqlalchemy import select, or_, and_, delete, func, case, cast, Integer, String
import logging


async def check_user(user_id: int) -> bool:
    """
    Проверка наличия пользователя в бд
    :param user_id:
    :return:
    """
    logging.info('check_user')
    async with async_session() as session:
        user = await session.scalar(select(Users).where(Users.user_id == user_id))
        if not user:
            return False
        else:
            return True


async def add_new_user(user_id: int, username: str, is_qr: bool) -> None:
    """
    Добавление нового пользователя
    :param user_id:
    :param username:
    :param is_qr:
    :return:
    """
    logging.info('add_new_user')
    async with async_session() as session:
        new_user = Users(user_id=user_id,
                         username=username,
                         is_qr=is_qr)
        session.add(new_user)
        await session.commit()


async def get_badd_photo(name: str):
    """
    Получение фотографии бадда
    :param name:
    :return:
    """
    logging.info('get_badd_photo')
    async with async_session() as session:
        photos = await session.scalar(select(Photos).where(Photos.id == 1))
        match name:
            case 'calogen-hondro':
                return photos.colagen_hondro, photos.colagen_hondro_caption
            case 'colagen-marm':
                return photos.colagen_marmelad, photos.colagen_marmelad_caption
            case 'multi-badd':
                return photos.multi_badd, photos.multi_badd_caption
            case 'omega':
                return photos.omega_3, photos.omega_3_caption
            case 'magniy-b6':
                return photos.magniy_b6, photos.magniy_b6_caption
            case 'cink':
                return photos.cink, photos.cink_caption
            case 'iron':
                return photos.iron, photos.iron_caption
            case '5-htp':
                return photos.htp_5, photos.htp_caption
            case 'hello':
                return photos.hello_photo


async def check_notify(user_id: int, badd_name: str) -> bool:
    """
    Проверка наличия напоминания
    :param user_id:
    :param badd_name:
    :return:
    """
    logging.info('check_notify')
    async with async_session() as session:
        notify = await session.scalar(select(Notify).where(Notify.user_id == user_id, Notify.badd_name == badd_name))
        if notify:
            return True
        else:
            return False


async def delete_notify(user_id: int, badd_name: str) -> None:
    """
    Удаление напоминания
    :param user_id:
    :param badd_name:
    :return:
    """
    logging.info('delete_notify')
    async with async_session() as session:
        notify = delete(Notify).where(Notify.user_id == user_id, Notify.badd_name == badd_name)
        await session.execute(notify)
        await session.commit()


async def add_new_notify(user_id: int, time: str, badd_name):
    """
    Добавление нового напоминания
    :param user_id:
    :param time:
    :param badd_name:
    :return:
    """
    logging.info('add_new_notify')
    async with async_session() as session:
        new_notify = Notify(user_id=user_id,
                            badd_name=badd_name,
                            time=time)
        session.add(new_notify)
        await session.commit()


async def add_user_to_contest(user_id: int, username: str, contest_id: int):
    """
    Добавления пользователя как участника конкурса
    :param user_id:
    :param username:
    :param contest_id:
    :return:
    """
    logging.info('add_user_to_contest')
    async with async_session() as session:
        contest_name = await session.scalar(select(Contests.short_name).where(Contests.id == contest_id, Contests.is_active == True))
        contest_time = await session.scalar(select(Contests.time_of_end).where(Contests.id == contest_id))
        user_in_contest = await session.scalar(select(UserContest).where(UserContest.user_id == user_id, UserContest.contest_name == contest_name))
        if contest_name:
            if not  user_in_contest:
                new_user = UserContest(user_id=user_id, username=username, contest_name=contest_name)
                session.add(new_user)
                await session.commit()

                return contest_time


async def check_user_in_contest(user_id: int, contest_id: int):
    """
    Проверка наличия пользователя в конкурсе
    :param user_id:
    :param contest_id:
    :return:
    """
    logging.info('check_user_in_contest')
    async with async_session() as session:
        contest = await session.scalar(select(Contests).where(Contests.id == contest_id,
                                                                         Contests.is_posted == True,
                                                                         Contests.is_active == True))
        logging.info(f'check_contest: {contest}')
        if contest:
            check = await session.scalar(select(UserContest.user_id).where(UserContest.user_id == user_id,
                                                                           UserContest.contest_name == contest.short_name))
            if check:
                logging.info('True')
                return contest.time_of_end
            else:
                logging.info('False')
                return False
        else:
            return True


async def check_only_user_in_contest(user_id: int) -> bool:
    """
    Проверка что пользователь учасввует в кнкурсе
    :param user_id:
    :return:
    """
    logging.info('check_only_user_in_contest')
    async with async_session() as session:
        contest = await session.scalars(select(Contests).where(Contests.is_posted == True,
                                                              Contests.is_active == True))
        contest = contest.all()
        contest = contest[-1]

        check = await session.scalar(select(UserContest.user_id).where(UserContest.user_id == user_id,
                                                                       UserContest.contest_name == contest.short_name))
        if check:
            logging.info('True')
            return contest.time_of_end
        else:
            logging.info('False')
            return False




async def get_videos(flag: str) -> str:
    """
    Получение видео
    :param flag:
    :return:
    """
    logging.info('get_videos')
    async with async_session() as session:
        videos = await session.scalar(select(Videos).where(Videos.id == 1))
        if flag == 'hello':
            return videos.hello_video
        if flag == 'faq':
            return videos.faq_video
        if flag == 'steps':
            return videos.steps_video
        if flag == 'end':
            return videos.end_video
        if flag == 'start':
            return videos.start_contest


async def get_event_message_id():
    """
    Получение id сообщения для учатсия в конкурсе
    :return:
    """
    logging.info('get_event_message_id')
    async with async_session() as session:
        message_id = await session.scalars(select(Contests.message_id).where(Contests.is_posted == True,
                                                                            Contests.is_active == True))
        message_id = message_id.all()
        if message_id:
            return message_id[-1]
        else:
            return None























