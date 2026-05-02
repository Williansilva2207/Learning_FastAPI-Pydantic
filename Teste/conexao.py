import httpx
from datetime import date
from dotenv import load_dotenv
from decimal import Decimal
import os
load_dotenv()
path = os.getenv("PATH")

def register(name:str, cpf: str, senha: str, born: date):
    playload = {"name": name,
            "cpf": cpf,
            "senha": senha,
            "born": born}
    with httpx.Client() as client:
        response = client.post(
            "http://localhost:8000/user",
            json = playload
            )
        return response

def loggin(cpf: str, senha: str):
    playload = {
        "username": cpf,
        "password": senha
    }
    with httpx.Client() as client:
        response = client.post(
            "http://localhost:8000/token",
            data = playload
        )
        return response.json()


def get_account(cpf: str, senha: str):
    playload = {
        "cpf": cpf,
        "senha": senha
    }
    with httpx.Client() as client:
        response = client.post(
            "http://localhost:8000/user/me",
            json = playload
        )
        return response.json()


def auth_headers(token: str):
    return {
        "Content-Type": "application/json",
        "Authorization": f"Bearer {token}"
    }

def deposito(cont: dict, valor: Decimal, token: str):
    playload= {
        "conta": cont,
        "valor": str(valor)
    }
    headers = auth_headers(token)

    with httpx.Client() as client:
        response = client.put(
            "http://localhost:8000/conta/deposito",
            json = playload,
            headers=headers
        )
        return response.json()

def saque(cont: dict, valor: Decimal, token: str):
    playload = {
        "conta": cont,
        "valor": str(valor)
    }
    headers = auth_headers(token)
    with httpx.Client() as client:
        response = client.put(
            "http://localhost:8000/conta/transicao",
            json = playload,
            headers=headers
        )
        if response.status_code == 200:
            return response.json()
        else:
            return "erro"

def all_transacoes(cont: int, token: str):
    url = f"http://localhost:8000/conta/{cont}/transacoes"
    headers = auth_headers(token)
    with httpx.Client() as client:
        response = client.get(
            url,
            headers=headers
        )
        if response.status_code == 200:

            return response.json()
        else:
            return "Bah, deu ruim"