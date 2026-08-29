from sqlalchemy import Enum, Float, ForeignKey, String
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column

from .constants import Slots


class Base(DeclarativeBase):
    pass


class UserModel(Base):
    __tablename__ = 'user'

    id: Mapped[int] = mapped_column(primary_key=True)
    username: Mapped[str] = mapped_column(String(64), unique=True)
    balance: Mapped[int] = mapped_column(Float, default=0)





class GamesModel(Base):
    __tablename__ = 'games'

    id: Mapped[int] = mapped_column(primary_key=True,autoincrement=True)
    user_is: Mapped[int] = mapped_column(ForeignKey('user.id', ondelete='CASCADE'))
    bet_amount: Mapped[int] = mapped_column(default=0)
    type_slot: Mapped[Slots] = mapped_column(Enum(Slots), default=Slots.STANDARD)
    winning: Mapped[int] = mapped_column(default=0)
    ratio: Mapped[float] = mapped_column(Float, default=0)
