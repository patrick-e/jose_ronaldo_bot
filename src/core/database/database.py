from sqlalchemy import (
    create_engine,
    MetaData,
    Table,
    Column,
    BigInteger,
    Integer,
    String,
    TIMESTAMP,
    select,
    update,
    func
)
from sqlalchemy.dialects.postgresql import insert as pg_insert
from src.core.settings.config import DB, HOST, PASSWORD, PORT, USER


# ENGINE

DATABASE_URL = f"postgresql+psycopg2://{USER}:{PASSWORD}@{HOST}:{PORT}/{DB}"
engine = create_engine(DATABASE_URL, echo=True, future=True)

metadata = MetaData()


# TABLE

users = Table(
    "users",
    metadata,
    Column("id", BigInteger, primary_key=True, autoincrement=True),
    Column("user_id", BigInteger, nullable=False),
    Column("points", Integer, nullable=False, server_default="0"),
    Column(
        "date",
        TIMESTAMP,
        nullable=False,
        server_default=func.now(),
        onupdate=func.now(),
    ),
    Column("color", String)
)


# DATABASE LAYER

class Database:

    @staticmethod
    def init_db():
        metadata.create_all(engine)

    @staticmethod
    def add_points(user_id: int, points: int):
        if user_id is None:
            raise ValueError("user_id não pode ser None")

        stmt = (
            pg_insert(users)
            .values(user_id=user_id, points=points)
            .on_conflict_do_update(
                index_elements=[users.c.user_id],
                set_={
                    "points": users.c.points + points,
                    "last_updated": func.now(),
                },
            )
        )

        with engine.begin() as con:
            con.execute(stmt)


    @staticmethod
    def remove_points(user_id: int, points: int):
        if user_id is None:
            raise ValueError("user_id não pode ser None")

        stmt = (
            update(users)
            .where(users.c.user_id == user_id)
            .values(
                points=users.c.points - points,
                last_updated=func.now(),
            )
        )

        with engine.begin() as con:
            con.execute(stmt)


    @staticmethod
    def get_points(user_id: int) -> int:
        if user_id is None:
            raise ValueError("user_id não pode ser None")

        stmt = select(users.c.points).where(users.c.user_id == user_id)

        with engine.connect() as con:
            result = con.execute(stmt).scalar()
            return result if result is not None else 0


    @staticmethod
    def get_top_users(limit: int = 10):
        stmt = (
            select(users.c.user_id, users.c.points)
            .order_by(users.c.points.desc())
            .limit(limit)
        )

        with engine.connect() as con:
            return con.execute(stmt).all()
        
    def get_all_users(self):
        stmt = select(users.c.user_id, users.c.points, users.c.last_updated)
        with engine.connect() as con:
            return con.execute(stmt).all()
