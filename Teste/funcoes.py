from conexao import register, loggin, get_account, deposito, saque, all_transacoes
from datetime import date
from decimal import Decimal

def criar_conta():
    print("Digite o seu nome:", end="\t")
    nome = input()
    print("Digite o seu cpf:", end="\t")
    cpf = input()
    print("Digite a sua senha:", end="\t")
    senha = input()
    print("Digite a sua data de nascimento:", end="\t")
    born = date(int(input("Ano: ")), int(input("Mes: ")), int(input("Dia: "))).isoformat()
    register(nome, cpf, senha, born)


def login_conta():
    print("Digite o seu cpf:", end=" ")
    cpf = input()
    print("Digite a sua senha:", end=" ")
    senha = input()
    token_response = loggin(cpf, senha)
    if "access_token" in token_response:
        conta = get_account(cpf, senha)
        return {"conta": conta, "access_token": token_response["access_token"]}
    return token_response


def fazer_deposito(cont: dict, token: str):
    print("Digite o valor do desposito:", end=" ")
    valor = Decimal(input())
    return deposito(cont, valor, token)


def realizar_saque(cont: dict, token: str):
    print("Digite o valor do desposito:", end=" ")
    valor = Decimal(input())
    return saque(cont, valor, token)


def pull_transacao(cont:int, token: str):
    return all_transacoes(cont, token)
    
