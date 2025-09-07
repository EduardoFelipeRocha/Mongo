# API com FastAPI & MongoDB

Este projeto oferece uma API CRUD para gerenciar usuários, usando FastAPI e MongoDB. A aplicação é containerizada com Docker e orquestrada via Docker Compose.

## Estrutura do Projeto

```
.
├── app/
│   ├── __init__.py
│   ├── main.py         # Inicializa o FastAPI e inclui as rotas
│   ├── db.py           # Conexão com o MongoDB
│   ├── models.py       # Modelos Pydantic dos usuários
│   └── routes.py       # Endpoints da API (CRUD)
├── docker-compose.yml  # Serviços (api, db)
├── Dockerfile          # Build da imagem FastAPI
└── requirements.txt    # Dependências Python
```

## Como Executar

### Pré-requisitos

- Docker
- Docker Compose

### Passos Rápidos

1. **Abra o terminal na pasta do projeto.**
2. **Execute:**
    ```sh
    docker-compose up --build
    ```
3. **Acesse a API:**  
   [http://localhost:8000](http://localhost:8000)

4. **Documentação interativa:**  
   [http://localhost:8000/docs](http://localhost:8000/docs)

## Endpoints da API

- `POST /users/` — Criar usuário
- `GET /users/` — Listar usuários
- `GET /users/{id}` — Buscar usuário por ID
- `PUT /users/{id}` — Atualizar usuário
- `DELETE /users/{id}` — Deletar usuário