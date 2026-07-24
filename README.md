# 🏦 SpinBank

Sistema bancário desenvolvido em **Python**, com foco em aprendizado de **Desenvolvimento Backend**, **Programação Orientada a Objetos**, **Arquitetura em Camadas** e **Banco de Dados Relacional**.

O objetivo do projeto é simular o funcionamento de um sistema bancário real, aplicando conceitos utilizados no mercado de desenvolvimento de software.

---

# 🚀 Tecnologias Utilizadas

* Python 3
* SQLite
* SQL
* Git
* GitHub

---

# 📚 Conceitos Aplicados

* Programação Orientada a Objetos (POO)
* Repository Pattern
* Service Layer
* Arquitetura em Camadas
* CRUD
* Modelagem de Banco de Dados
* Relacionamentos com Foreign Keys
* Hash de Senhas
* Sistema de Login
* Controle de Permissões (Roles)
* Organização de Projeto

---

# 📂 Estrutura do Projeto

```text
SpinBank/
│
├── app_folder/
│   ├── model_folder/
│   ├── repository_folder/
│   ├── service_folder/
│   ├── database_folder/
│   └── utils/
│
├── main.py
│
├── requirements.txt
│
└── README.md
```

---

# 👤 Funcionalidades

## Usuários

* Cadastro de usuários
* Login
* Autenticação por senha
* Hash seguro de senhas
* Controle de níveis de acesso

---

## Clientes

* Cadastro de clientes
* Associação entre usuário e cliente
* Validação de dados
* Persistência em banco de dados

---

## Banco de Dados

* Cadastro de informações
* Consultas SQL
* Relacionamentos entre tabelas
* Utilização de Chaves Primárias (Primary Keys)
* Utilização de Chaves Estrangeiras (Foreign Keys)

---

# 🔐 Controle de Permissões

O sistema possui diferentes níveis de acesso.

| Cargo         | Permissão                 |
| ------------- | ------------------------- |
| Cliente       | Operações básicas         |
| Funcionário   | Atendimento aos clientes  |
| Gerente       | Gerenciamento operacional |
| Administrador | Controle total do sistema |

---

# 💾 Banco de Dados

O projeto utiliza **SQLite** como banco de dados relacional.

Exemplo de relacionamento entre as tabelas:

```text
USUARIO
--------
id
username
senha_hash
role

        │
        │ 1 : 1
        ▼

CLIENTE
--------
id
id_usuario (FK)
nome_completo
cpf
telefone
email
endereco
```

---

# ▶️ Como executar

## Clone o repositório

```bash
git clone https://github.com/SEU-USUARIO/SpinBank.git
```

Entre na pasta

```bash
cd SpinBank
```

Crie um ambiente virtual

### Windows

```bash
python -m venv .venv
```

Ative

```bash
.venv\Scripts\activate
```

Instale as dependências

```bash
pip install -r requirements.txt
```

Execute

```bash
python main.py
```

---

# 🎯 Objetivo do Projeto

Este projeto foi desenvolvido com fins de estudo para consolidar conhecimentos em desenvolvimento Backend utilizando Python.

Durante seu desenvolvimento foram aplicados conceitos fundamentais presentes em sistemas reais, como:

* Arquitetura em camadas
* Organização de código
* Separação de responsabilidades
* Modelagem de banco de dados
* Persistência de dados
* Segurança de autenticação

---

# 📈 Próximas Implementações

* API REST com FastAPI
* PostgreSQL
* SQLAlchemy
* JWT Authentication
* Docker
* Testes Automatizados
* Logging
* Deploy em nuvem

---

# 👨‍💻 Autor

**Enzo Spinelli Matheus**

Estudante de Análise e Desenvolvimento de Sistemas pela Universidade Presbiteriana Mackenzie.

Desenvolvedor Backend em formação, com foco em Python, Banco de Dados e Arquitetura de Software.
