from flask_sqlalchemy import SQLAlchemy
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column
from sqlalchemy import ForeignKey, UniqueConstraint

class Base(DeclarativeBase):
    pass


db = SQLALCHEMY(model_class=Base)

class User(db.Model):

    __tablename__ = 'user'

    id:Mapped[int] = mapped_column(primary_key=True, autoincrement=True)
    email:Mapped[str] = mapped_column(unique=True, nullable=False)
    password:Mapped[
