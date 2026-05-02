from core.database import Base, engine
from sqlalchemy import select, or_, and_
from sqlalchemy.orm import Session
from DataBase.models import UserModel, ContaModel, TransacaoModel
from schema.ModelBank import Conta
from datetime import date
from security import get_password_hash
from decimal import Decimal
def create_table():
    try:
        Base.metadata.create_all(bind=engine)
    except Exception as e:
        return f"Ocorreu um erro do tipo {e}"
    
def post_user(cpf: str, name: str, senha: str, born: date, session: Session ):
   if check_user(cpf, senha, session):
       return "cpf or password already exist"
   else:
       hash_password = get_password_hash(senha)
       db_user = UserModel(name = name, senha = hash_password, cpf = cpf, born = born)
       criar_conta(cpf, session)
       session.add(db_user)
       session.commit()
       session.refresh(db_user)
       db_user.clean_password = senha
       return db_user
       

def check_user(cpf: str, senha: str, session: Session):
    db_user = session.scalar(select(UserModel).where(or_(UserModel.senha == senha, UserModel.cpf == cpf)))
    if db_user:
        return True
    else:
        return False
    
def check_contUser(cpf: str, senha: str, session: Session):
    db_user = session.scalar(select(UserModel).where(and_(UserModel.senha == senha, UserModel.cpf == cpf)))
    if db_user:
        return True
    else:
        return False
    
def criar_conta(cpf: str, session: Session):
    db_conta = ContaModel(id_bank = 1, id_user = cpf, saldo = 00.00)
    session.add(db_conta)
    session.commit()
    session.refresh(db_conta)

def registrar_transicao(id_conta: int, valor: Decimal, session: Session):
    db_transicao = TransacaoModel(id_conta = id_conta, valor = valor, data = date.today())
    session.add(db_transicao)
    session.commit()
    session.refresh(db_transicao)

def get_conta(cpf: str, senha:int, session: Session):
    if check_contUser(cpf, senha, session):
        db = select(ContaModel).where(ContaModel.id_user == cpf)
        conta = session.scalar(db)
        return conta
    else:
        return "Not found"
    
def deposite_conta(cont: Conta, valor:Decimal, session: Session):
    try:
        db = select(ContaModel).where(ContaModel.id_user == cont.id_user)
        conta = session.scalar(db)
        if conta:
            conta.saldo += valor
            session.commit()
            registrar_transicao(cont.id_cont, valor, session)
            session.refresh(conta)
            return conta
            
        else:
            return "Erro em compatibilidade"
        
        
    except Exception as e:
        return f"Erro do tipo {e}, tente posteriormente."

def transi_conta(cont: Conta, valor: Decimal, session: Session):
    db = select(ContaModel).where(ContaModel.id_user == cont.id_user)
    conta = session.scalar(db)
    if checar_transicao(cont.saldo, valor) and conta:
        conta.saldo -= valor
        session.commit()
        registrar_transicao(cont.id_cont, valor, session)
        session.refresh(conta)
        return conta
    
    else:
        return "Você não tem saldo o suficiente"    

def checar_transicao(saldo: Decimal, valor: Decimal):
    if saldo >= valor:
        return True
    else:
        return False    
    
def transacoes(id_cont: int, session: Session):
    transacoes = session.query(TransacaoModel).filter(TransacaoModel.id_conta== id_cont).all()
    if transacoes:
        return transacoes
    else:
        return "Not found"
