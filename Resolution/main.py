from http import HTTPStatus
from fastapi import FastAPI, Depends, HTTPException
from DataBase.functions import create_table, post_user, get_conta, deposite_conta, transi_conta, transacoes
from sqlalchemy import select
from sqlalchemy.orm import Session
from schema.ModelBank import User, Conta, UserLogin, Transacoes, Token
from decimal import Decimal
from fastapi.security import OAuth2PasswordRequestForm
from core.database import manager_db
from security import create_access_token, verify_password
from DataBase.models import UserModel, ContaModel, TransacaoModel
app = FastAPI()

create_table()

@app.post("/user")
async def user_create(user: User, session: Session = Depends(manager_db)):
    return post_user(user.cpf, user.name, user.senha, user.born, session)
    
@app.post("/user/me")
async def read_conta(user: UserLogin, session: Session = Depends(manager_db)):
    return get_conta(user.cpf, user.senha, session)

@app.put("/conta/deposito")
async def depositar_conta(deposito: Transacoes, session: Session = Depends(manager_db)):
   if deposito.valor < 0:
       return "Valor não permitido"
   return deposite_conta(deposito.conta, deposito.valor, session)

@app.put("/conta/transicao")
async def transicao_conta(deposito: Transacoes, session: Session = Depends(manager_db)):
    if deposito.valor < 0:
       return "Valor não permitido"
    return transi_conta(deposito.conta, deposito.valor, session)

@app.get("/conta/{id_conta}/transacoes")
async def read_transacoes(id_conta: int, sesseion: Session = Depends(manager_db)):
    return transacoes(id_conta, sesseion)

@app.post('/token', response_model=Token)
def login_for_access_token( form_data: OAuth2PasswordRequestForm = Depends(), session: Session = Depends(manager_db),):

    user = session.scalar(select(UserModel).where(UserModel.cpf == form_data.username)) 

    if not user:
        raise HTTPException(
            status_code=HTTPStatus.UNAUTHORIZED,
            detail='Incorrect email or password'
        )

    if not verify_password(form_data.password, user.senha):
        raise HTTPException(
            status_code=HTTPStatus.UNAUTHORIZED,
            detail='Incorrect email or password'
        )

    access_token = create_access_token(data={'sub': user.cpf})

    return {'access_token': access_token, 'token_type': 'bearer'}