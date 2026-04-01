from database.models import async_session, Users, Photos, Contests, Notify, UserContest
from sqlalchemy import select, or_, and_, delete, func, case, cast, Integer, String
import logging
import random

async def select_notify(time: str) -> list:
    """
    Получение id и названия бада для напоминания
    :param time:
    :return:
    """
    logging.info('select_notify')
    async with async_session() as session:
        users = await session.scalars(select(Notify).where(Notify.time == time))
        return users.all()


async def update_days_cnt(name: str, user_id: int) -> None:
    """
    + 1 день приема после уведомления
    :param name:
    :param user_id:
    :return:
    """
    logging.info('update_days_cnt')
    async with async_session() as session:
        notify = await session.scalar(select(Notify).where(Notify.user_id == user_id, Notify.badd_name == name))
        days_cnt = notify.cnt
        notify.cnt = days_cnt + 1
        await session.commit()


async def contest_to_post(data: str):
    """
    Получение конкурса для поста
    :param data:
    :return:
    """
    logging.info('contest_to_post')
    async with async_session() as session:
        contest = await session.scalar(select(Contests).where(Contests.time_of_post == data, Contests.is_active == True))
        if contest:
            contest.is_posted = True
            await session.commit()

            contest = await session.scalar(
                select(Contests).where(Contests.time_of_post == data, Contests.is_active == True))

            return contest.__dict__
        else:
            return None


async def select_contest_to_end(data: str):
    """
    Получение конкурса для подведения итогов
    :param data:
    :return:
    """
    logging.info('select_contest_to_end')
    async with async_session() as session:
        contest = await session.scalar(select(Contests).where(Contests.time_of_end == data, Contests.is_active == True))
        if contest:
            print(contest.__dict__)
            cnt = contest.winners_cnt
            users = await session.scalars(select(UserContest.username).where(UserContest.contest_name == contest.short_name))
            users = users.all()

            winners_list = []
            winners_str = ''

            if cnt < len(users):
                while len(winners_list) < cnt:
                    winner = random.choice(users)
                    if winner != '---' and winner not in winners_list:
                        winners_list.append(winner)
                        winners_str += str(winner) + '|'
            else:
                for user in users:
                    winners_list.append(user)
                    winners_str += str(user) + '|'

            contest.is_active = False
            contest.winners = winners_str
            await session.commit()

            contest = await session.scalar(
                select(Contests).where(Contests.time_of_end == data))
            print(123123)
            return contest.__dict__, winners_list
        else:
            return None, None


async def update_message_id(message_id: int, contest_id: int) -> None:
    """
    Обновление id сообщения для поста
    :param message_id:
    :param contest_id:
    :return:
    """
    logging.info('update_message_id')
    async with async_session() as session:
        contest = await session.scalar(select(Contests).where(Contests.id == contest_id))
        contest.message_id = message_id
        await session.commit()





















