from funcoes import criar_conta, login_conta, fazer_deposito, realizar_saque, pull_transacao
MENU = """________Escolha a Opcao________
Digite 1: Criar conta
Digite 2: Realizar Login
Digite 3: Fazer Um Deposito
Digite 4: Fazer Um Saque
Digite 5: Ver transações
Digite 0: Para sair"""
session = {"conta": None, "token": None}

while True:
    print(MENU)
    choice = int(input())

    if choice == 1:
        criar_conta()
        
    elif choice == 2:
        login_response = login_conta()
        if isinstance(login_response, dict) and "access_token" in login_response:
            session["conta"] = login_response["conta"]
            session["token"] = login_response["access_token"]
            print("Login realizado com sucesso.")
            print(session["conta"])
        else:
            print("Falha no login:", login_response)

    elif choice == 3:
        if session["conta"] and session["token"]:
            checagem = fazer_deposito(session["conta"], session["token"])
            if isinstance(checagem, dict):
                session["conta"] = checagem
                print(session["conta"])
            else:
                print("Erro na operacao")
        else:
            print("Por favor, faça o seu login.")

    elif choice == 4:
        if session["conta"] and session["token"]:
            checagem = realizar_saque(session["conta"], session["token"])
            if isinstance(checagem, dict):
                session["conta"] = checagem
                print(f"Saque realizado com sucesso, você tem agora {session['conta']['saldo']}")
            else:
                print("Erro na operação")
        else:
            print("Por favor, faça o seu login.")

    elif choice == 5:
        if session["conta"] and session["token"]:
            print(pull_transacao(session["conta"]["id_cont"], session["token"]))
        else:
            print("Por favor, faça o seu login.")
    elif choice == 0:
        break

