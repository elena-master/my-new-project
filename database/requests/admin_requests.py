from database.models import async_session, Users, Photos, Contests, UserContest, Videos
from sqlalchemy import select, or_, and_, delete, func, case, cast, Integer, String
import logging


async def update_photos(data: list, texts: list) -> None:
    """
    Обновление фотографий
    :param data:
    :param texts:
    :return:
    """
    logging.info('update_photos')
    async with async_session() as session:
        photos = await session.scalar(select(Photos).where(Photos.id == 1))
        if photos:
            photos.colagen_hondro=data[0]
            photos.colagen_marmelad=data[1]
            photos.multi_badd=data[2]
            photos.omega_3=data[3]
            photos.magniy_b6=data[4]
            photos.cink=data[5]
            photos.iron=data[6]
            photos.htp_5=data[7]
            photos.hello_photo=data[8]

            photos.omega_3_caption=texts[0]
            photos.magniy_b6_caption=texts[1]
            photos.iron_caption=texts[2]
            photos.colagen_marmelad_caption=texts[3]
            photos.multi_badd_caption=texts[4]
            photos.colagen_hondro_caption=texts[5]
            photos.cink_caption=texts[6]
            photos.htp_caption=texts[7]

            await session.commit()

        else:
            new_photos = Photos(colagen_hondro=data[0],
                                colagen_marmelad=data[1],
                                multi_badd=data[2],
                                omega_3=data[3],
                                magniy_b6=data[4],
                                cink=data[5],
                                iron=data[6],
                                htp_5=data[7],
                                hello_photo=data[8],

                                omega_3_caption=texts[0],
                                magniy_b6_caption=texts[1],
                                iron_caption=texts[2],
                                colagen_marmelad_caption=texts[3],
                                multi_badd_caption=texts[4],
                                colagen_hondro_caption=texts[5],
                                cink_caption=texts[6],
                                htp_caption=texts[7]
                                )
            session.add(new_photos)
            await session.commit()


async def update_videos(data: list) -> None:
    """
    Обновление id видео
    :param data:
    :return:
    """
    logging.info('update_videos')
    async with async_session() as session:
        videos = await session.scalar(select(Videos).where(Videos.id == 1))
        if videos:
            videos.hello_video=data[0]
            videos.faq_video=data[1]
            videos.steps_video=data[2]
            videos.end_video=data[3]
            videos.start_contest=data[4]
            await session.commit()

        else:
            new_videos=Videos(
                hello_video=data[0],
                faq_video = data[1],
                steps_video = data[2],
                end_video = data[3],
                start_contest=data[4]
            )
            session.add(new_videos)
            await session.commit()


async def create_new_post(data: dict) -> None:
    """
    Добавление нового розыгрыша
    :param data:
    :return:
    """
    logging.info('create_new_post')
    async with async_session() as session:
        new_contest = Contests(**data)
        session.add(new_contest)
        await session.commit()


async def get_all_contests() -> list:
    """
    Получение всех конкурсов
    :return:
    """
    logging.info('get_all_contests')
    async with async_session() as session:
        contests = await session.scalars(select(Contests.short_name))
        return contests.all()


async def get_contest_by_filter(filter: str) -> list:
    """
    Получение конкурсов по фильтру
    :param filter:
    :return:
    """
    logging.info('get_contest_by_filter')
    async with async_session() as session:
        if filter == 'dont-pub':
            data = await session.scalars(select(Contests.short_name).where(Contests.is_posted == False))
            data = data.all()
        if filter == 'active':
            data = await session.scalars(select(Contests.short_name).where(Contests.is_posted == True, Contests.is_active == True))
            data = data.all()
        if filter == 'archive':
            data = await session.scalars(select(Contests.short_name).where(Contests.is_active == False))
            data = data.all()

        return data


async def get_contest_by_short_name(short_name: str) -> dict:
    """
    Получение конкурса по короткому названию
    :param short_name:
    :return:
    """
    logging.info('get_contest_by_short_name')
    async with async_session() as session:
        contest = await session.scalar(select(Contests).where(Contests.short_name == short_name))
        return contest.__dict__


async def delete_contest(short_name: str):
    """
    Удаление конкурса
    :param short_name:
    :return:
    """
    logging.info('confirm_delete')
    async with async_session() as session:
        contest = delete(Contests).where(Contests.short_name == short_name)
        await session.execute(contest)
        await session.commit()

        users_list = await session.scalars(select(UserContest.user_id).where(UserContest.contest_name == short_name))
        users_list = users_list.all()

        users = delete(UserContest).where(UserContest.contest_name == short_name)
        await session.execute(users)
        await session.commit()

        return users_list

async def get_winners_by_name(short_name: str) -> str:
    """
    Получение списка победителей
    :param short_name:
    :return:
    """
    logging.info('get_winners_by_name')
    async with async_session() as session:
        winners = await session.scalar(select(Contests.winners).where(Contests.short_name == short_name))
        return winners


async def select_ids_to_newslatter(type: str) -> list:
    """
    Получение id пользователей для рассылки
    :param type:
    :return:
    """
    logging.info('select_ids_to_newslatter')
    async with async_session() as session:
        if type == 'all':
            users_list = await session.scalars(select(Users.user_id))
            users_list = users_list.all()
            return users_list
        else:
            users_list = await session.scalars(select(UserContest.user_id).where(UserContest.contest_name == type))
            users_list = users_list.all()
            return users_list


async def check_short_name(name: str) -> bool:
    """
    Проверка уникльности описания конкруса
    :param name:
    :return:
    """
    logging.info('check_short_name')
    async with async_session() as session:
        check = await session.scalar(select(Contests.id).where(Contests.short_name == name))
        if check:
            return True
        else:
            return False


async def select_users_in_contest(contest_name: str) -> str:
    """
    Получение списка пользователей участвующих в конкурсе
    :param contest_name:
    :return:
    """
    logging.info('select_users_in_contest')
    async with async_session() as session:
        users = await session.scalars(select(UserContest.username).where(UserContest.contest_name == contest_name))
        users = users.all()

        text = ''
        for user in users:
            if user != '---':
                text += f'{users.index(user) + 1}) {user}\n'
        return text













