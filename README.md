# 📌 API Bancária Simulada com FastAPI, SQLAlchemy e JWT

## 🎯 Objetivo

Este projeto tem como finalidade consolidar conhecimentos práticos em desenvolvimento de APIs utilizando o ecossistema Python moderno.

A aplicação simula operações básicas de um sistema bancário, com foco nos seguintes conceitos:

- Construção de APIs REST com FastAPI
- Mapeamento objeto-relacional (ORM) com SQLAlchemy
- Controle de versão de banco de dados com Alembic (migrations)
- Autenticação e autorização baseada em JWT (JSON Web Token)
- Estruturação de projeto backend escalável

> ⚠️ Este projeto é voltado para aprendizado e não deve ser utilizado em produção.

---

## 🛠️ Ferramentas Necessárias

- Python 3.10+
- pip
- Virtualenv (opcional, mas recomendado)
- Banco de dados (SQLite ou PostgreSQL)
- Git (opcional)

### Dependências principais
```
fastapi
uvicorn
sqlalchemy
alembic
python-dotenv
passlib
python-jose
```
## 🚀 Melhorias Futuras
### 🔐 Segurança
- Implementar refresh tokens
- Rotação de chave JWT
- Rate limiting
### 🏦 Funcionalidades
- Transferência entre contas
- Histórico de transações
- Controle de saldo com consistência transacional (ACID)
### 🧱 Arquitetura
- Separação mais rígida de camadas
- Injeção de dependência avançada
- Testes automatizados com pytest
### ⚙️ Infraestrutura
- Dockerização
- CI/CD
- Deploy em cloud (AWS, Railway, etc.)
### 📊 Observabilidade
- Logging estruturado
