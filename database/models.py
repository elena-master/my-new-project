from sqlalchemy import String, Integer, Boolean, BigInteger, MetaData, Table, select
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column, sessionmaker
from sqlalchemy.ext.asyncio import AsyncAttrs, async_sessionmaker, create_async_engine, AsyncSession


engine = create_async_engine('sqlite+aiosqlite:///database/database.sql')

async_session = async_sessionmaker(engine)


class Base(AsyncAttrs, DeclarativeBase):
    pass


class Users(Base):
    __tablename__ = 'Users'
    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    user_id: Mapped[int] = mapped_column(BigInteger, default=0)
    username: Mapped[str] = mapped_column(String, default='---')
    blocked_bot: Mapped[bool] = mapped_column(Boolean, default=False)
    is_qr: Mapped[bool] = mapped_column(Boolean, default=False)


class Notify(Base):
    __tablename__ = 'Notify'
    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    user_id: Mapped[int] = mapped_column(BigInteger, default=0)
    badd_name: Mapped[str] = mapped_column(String, default='---')
    cnt: Mapped[int] = mapped_column(String, default=1)
    time: Mapped[str] = mapped_column(String, default='---')


class Photos(Base):
    __tablename__ = 'Photos'
    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    hello_photo: Mapped[str] = mapped_column(String, default='-')
    colagen_hondro: Mapped[str] = mapped_column(String, default='-')
    colagen_marmelad: Mapped[str] = mapped_column(String, default='-')
    multi_badd: Mapped[str] = mapped_column(String, default='-')
    omega_3: Mapped[str] = mapped_column(String, default='-')
    magniy_b6: Mapped[str] = mapped_column(String, default='-')
    cink: Mapped[str] = mapped_column(String, default='-')
    iron: Mapped[str] = mapped_column(String, default='-')
    htp_5: Mapped[str] = mapped_column(String, default='-')
    colagen_hondro_caption: Mapped[str] = mapped_column(String, default='-')
    colagen_marmelad_caption: Mapped[str] = mapped_column(String, default='-')
    multi_badd_caption: Mapped[str] = mapped_column(String, default='-')
    omega_3_caption: Mapped[str] = mapped_column(String, default='-')
    magniy_b6_caption: Mapped[str] = mapped_column(String, default='-')
    cink_caption: Mapped[str] = mapped_column(String, default='-')
    iron_caption: Mapped[str] = mapped_column(String, default='-')
    htp_caption: Mapped[str] = mapped_column(String, default='-')


class Videos(Base):
    __tablename__ = 'Videos'
    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    hello_video: Mapped[str] = mapped_column(String, default='-')
    faq_video: Mapped[str] = mapped_column(String, default='-')
    steps_video: Mapped[str] = mapped_column(String, default='-')
    end_video: Mapped[str] = mapped_column(String, default='-')
    start_contest: Mapped[str] = mapped_column(String, default='-')



class Contests(Base):
    __tablename__ = 'Contests'
    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    main_text: Mapped[str] = mapped_column(String, default='-')
    media: Mapped[str] = mapped_column(String, default='-')
    time_of_post: Mapped[str] = mapped_column(String, default='-')
    time_of_end: Mapped[str] = mapped_column(String, default='-')
    button_text: Mapped[str] = mapped_column(String, default='-')
    end_text: Mapped[str] = mapped_column(String, default='-')
    winners_cnt: Mapped[int] = mapped_column(Integer, default=1)
    short_name: Mapped[str] = mapped_column(String, default='-')
    winners: Mapped[str] = mapped_column(String, default='-')
    message_id: Mapped[int] = mapped_column(BigInteger, default='-')
    is_active: Mapped[bool] = mapped_column(Boolean, default=True)
    is_posted: Mapped[bool] = mapped_column(Boolean, default=False)


class UserContest(Base):
    __tablename__ = 'UserContest'
    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    user_id: Mapped[int] = mapped_column(Integer, default=0)
    username: Mapped[str] = mapped_column(String, default='---')
    contest_name :Mapped[str] = mapped_column(String, default='-')



async def async_main():
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)
