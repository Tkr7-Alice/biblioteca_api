# 📚 Biblioteca Fácil API

API desenvolvida com **FastAPI** para gerenciamento de livros e empréstimos em uma biblioteca comunitária.

---

## 🚀 Tecnologias utilizadas

* Python
* FastAPI
* Uvicorn
* Pydantic

---

## 🎯 Objetivo

Fornecer uma API simples e organizada para:

* cadastrar livros
* listar livros
* consultar livros
* realizar empréstimos
* registrar devoluções

---

## 🧱 Arquitetura do projeto

O projeto segue uma estrutura em camadas:

```
app/
├── api/            # rotas (HTTP)
├── schemas/        # validação de dados
├── services/       # regras de negócio
├── repositories/   # acesso aos dados
├── db/             # banco em memória
└── main.py         # inicialização da API
```

---

## ▶️ Como executar o projeto

```bash
# entrar na pasta backend
cd backend

# ativar ambiente virtual (Windows)
venv\Scripts\activate

# instalar dependências
pip install -r requirements.txt

# rodar servidor
uvicorn app.main:app --reload
```

---

## 🌐 Documentação da API

Após iniciar o servidor:

* Swagger: http://127.0.0.1:8000/docs

---

## 📌 Endpoints principais

### 📚 Livros

| Método | Rota             | Descrição               |
| ------ | ---------------- | ----------------------- |
| POST   | /livros          | Cadastrar livro         |
| GET    | /livros          | Listar livros           |
| GET    | /livros/{codigo} | Buscar livro por código |

---

### 🔁 Empréstimos

| Método | Rota                            | Descrição           |
| ------ | ------------------------------- | ------------------- |
| POST   | /emprestimos                    | Realizar empréstimo |
| PATCH  | /emprestimos/devolucao/{codigo} | Devolver livro      |

---

## 🧪 Exemplos de requisição

### Criar livro

```json
{
  "titulo": "Dom Casmurro",
  "autor": "Machado de Assis",
  "codigo": "LIV001"
}
```

---

### Realizar empréstimo

```json
{
  "codigo_livro": "LIV001",
  "nome_leitor": "Ana",
  "data_emprestimo": "2026-03-18"
}
```

---

## ⚠️ Regras de negócio

* não é permitido cadastrar livros com código duplicado
* todo livro inicia como **disponível**
* não é possível emprestar um livro já emprestado
* não é possível devolver um livro já disponível

---

## 📌 Observações

* os dados são armazenados em memória (perdidos ao reiniciar o servidor)
* projeto com foco educacional utilizando arquitetura em camadas

---

## 👨‍💻 Autor

Projeto desenvolvido para prática de back-end com FastAPI.
