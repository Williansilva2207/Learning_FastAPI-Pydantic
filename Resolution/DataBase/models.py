from sqlalchemy import Integer, String, ForeignKey, Date, Numeric
from sqlalchemy.orm import Mapped, mapped_column
from decimal import Decimal
from datetime import date
from core.database import Base

class UserModel(Base):
    __tablename__ = 'users'

    cpf: Mapped[str] = mapped_column(String(14), primary_key = True)
    name: Mapped[str] = mapped_column(String(150))
    senha: Mapped[str] = mapped_column(String(150))
    born: Mapped[date] = mapped_column(Date)

class TransacaoModel(Base):
    __tablename__ = 'transacao'

    id_conta: Mapped[int] = mapped_column(ForeignKey("conta.id_cont"))
    id_trans: Mapped[int] = mapped_column(autoincrement = True, primary_key = True)
    valor: Mapped[Decimal] = mapped_column(Numeric(precision=10, scale=2))
    data: Mapped[date] = mapped_column(Date)


class ContaModel(Base):
    __tablename__ = 'conta'

    id_cont: Mapped[int] = mapped_column(autoincrement = True, primary_key = True)
    id_bank: Mapped[int] = mapped_column(Integer)
    id_user: Mapped[str] = mapped_column(ForeignKey("users.cpf"))
    saldo: Mapped[Decimal] = mapped_column(Numeric(precision=10, scale=2))
    



