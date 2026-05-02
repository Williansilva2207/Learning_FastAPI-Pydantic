from pydantic import BaseModel, PastDate
from decimal import Decimal

class User(BaseModel):
    cpf: str
    name: str
    senha: str
    born: PastDate
    
class Conta(BaseModel):
    id_cont: int
    id_bank: int
    id_user: str
    saldo: Decimal

class Transacao(BaseModel):
    conta: Conta
    id_trans: int
    valor: Decimal
    date: PastDate

class UserLogin(BaseModel):
    cpf: str
    senha: str

class Transacoes(BaseModel):
    conta: Conta
    valor: Decimal

class Token(BaseModel):
    access_token: str
    token_type: str