# TodoList Flask

### Aplicação web de gerenciamento de tarefas desenvolvida com Flask e PostgreSQL

Uma aplicação web de **To-Do List** desenvolvida em Python utilizando o framework **Flask**. O projeto implementa autenticação de usuários, persistência de dados em PostgreSQL e operações de criação, edição e exclusão de tarefas.

O projeto foi desenvolvido como atividade final da disciplina **Paradigmas de Linguagens de Programação em Python**.

---
## Funcionalidades

### Autenticação

* Cadastro de usuários;
* Login com matrícula e senha;
* Logout;
* Controle de sessão;
* Rotas protegidas para usuários autenticados;
* Senhas armazenadas utilizando hash seguro.

A autenticação e o gerenciamento das sessões são realizados através do **Flask-Login**, enquanto o hash das senhas utiliza as ferramentas de segurança do **Werkzeug**.

### Gerenciamento de tarefas

Usuários autenticados podem:

* Criar tarefas;
* Definir uma data para cada tarefa;
* Visualizar tarefas;
* Editar tarefas;
* Excluir tarefas;
* Visualizar as tarefas organizadas por data.

Cada tarefa é associada ao usuário que a criou, impedindo que um usuário edite ou exclua tarefas pertencentes a outra conta.

---

## Tecnologias

| Tecnologia           | Utilização                              |
| -------------------- | --------------------------------------- |
| **Python**           | Linguagem principal                     |
| **Flask**            | Framework web                           |
| **PostgreSQL**       | Banco de dados                          |
| **Flask-SQLAlchemy** | ORM e integração com o banco            |
| **SQLAlchemy**       | Mapeamento objeto-relacional            |
| **Flask-Login**      | Autenticação e gerenciamento de sessões |
| **Werkzeug**         | Hash e verificação de senhas            |
| **Jinja2**           | Renderização dos templates HTML         |
| **psycopg2**         | Driver PostgreSQL                       |

As dependências e versões utilizadas estão disponíveis em `requirements.txt`.

---

## Arquitetura

O projeto utiliza uma arquitetura simples baseada no padrão tradicional de aplicações Flask:

```text
TodoList-Flask/
│
├── app.py
│
├── templates/
│   ├── index.html
│   ├── editar.html
│   └── registrar.html
│
├── requirements.txt
└── README.md
```

A aplicação concentra a configuração, modelos, autenticação e rotas em `app.py`, enquanto os templates são responsáveis pela camada de apresentação.

### Fluxo da aplicação

```text
              ┌──────────────┐
              │    Browser   │
              └──────┬───────┘
                     │
                     ▼
              ┌──────────────┐
              │    Flask     │
              │    Routes    │
              └──────┬───────┘
                     │
          ┌──────────┴──────────┐
          ▼                     ▼
   ┌─────────────┐       ┌─────────────┐
   │ Flask-Login │       │   Jinja2    │
   │    Auth     │       │  Templates  │
   └─────────────┘       └─────────────┘
          │
          ▼
   ┌────────────────┐
   │ Flask-SQLAlchemy│
   └───────┬────────┘
           │
           ▼
   ┌────────────────┐
   │   PostgreSQL   │
   └────────────────┘
```

---

## Modelo de dados

O banco possui duas entidades principais:

```text
Usuario
│
├── id
├── nome
├── matricula
└── senha
     │
     │ 1:N
     ▼
Tarefa
├── id
├── texto
├── data
└── usuario_id
```

Cada usuário pode possuir várias tarefas, enquanto cada tarefa pertence obrigatoriamente a um usuário.

Essa relação é implementada utilizando uma chave estrangeira entre `tarefas.usuario_id` e `usuarios.id`.

---

## Segurança

### Hash de senhas

As senhas não são armazenadas diretamente no banco.
Durante o cadastro, a senha é transformada em um hash através do Werkzeug:

```python
generate_password_hash(senha)
```

Durante o login, o sistema verifica a senha utilizando:

```python
check_password_hash(usuario.senha, senha)
```

Isso evita armazenar as senhas dos usuários em texto puro.

### Controle de acesso

Rotas que modificam tarefas exigem autenticação:

```python
@login_required
```

Além disso, antes de editar ou excluir uma tarefa, o sistema verifica se ela pertence ao usuário autenticado.

---

## Rotas principais

| Método | Rota            | Descrição                | Autenticação |
| ------ | --------------- | ------------------------ | ------------ |
| `GET`  | `/`             | Página principal e login | Não          |
| `POST` | `/`             | Realiza login            | Não          |
| `POST` | `/adicionar`    | Cria uma tarefa          | Sim          |
| `GET`  | `/editar/<id>`  | Abre edição da tarefa    | Sim          |
| `POST` | `/editar/<id>`  | Atualiza uma tarefa      | Sim          |
| `GET`  | `/remover/<id>` | Remove uma tarefa        | Sim          |
| `GET`  | `/logout`       | Encerra a sessão         | Sim          |
| `GET`  | `/registrar`    | Página de cadastro       | Não          |
| `POST` | `/registrar`    | Cria um usuário          | Não          |

---

## Como executar

### Pré-requisitos

Você precisará ter instalado:

* Python 3;
* PostgreSQL;
* `pip`.

### 1. Clone o repositório

```bash
git clone https://github.com/IvoJunior0/TodoList-Flask.git
cd TodoList-Flask
```

### 2. Crie um ambiente virtual

Linux/macOS:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

Windows:

```powershell
python -m venv .venv
.venv\Scripts\activate
```

### 3. Instale as dependências

```bash
pip install -r requirements.txt
```

### 4. Configure o PostgreSQL

Crie um banco de dados PostgreSQL para a aplicação.

Por padrão, a configuração atualmente presente no projeto utiliza:

```text
postgresql://postgres:<senha>@localhost:5432/crud_flask
```

> Recomenda-se alterar essa configuração para utilizar variáveis de ambiente antes de utilizar a aplicação fora de um ambiente local.

### 5. Execute a aplicação

```bash
python app.py
```

A aplicação estará disponível em:

```text
http://127.0.0.1:5000
```

---

## Licença

Este projeto foi desenvolvido para fins acadêmicos e de aprendizado.
