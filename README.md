# 📦 Sistema de Estoque (Python + SQLAlchemy)

Sistema simples de gerenciamento de estoque desenvolvido em Python, utilizando SQLAlchemy para persistência de dados em banco SQLite.

---

## 🚀 Funcionalidades

* ✅ Cadastrar produtos
* 📋 Listar produtos
* ✏️ Atualizar informações (nome, preço, quantidade)
* ❌ Remover produtos
* 💾 Persistência em banco de dados SQLite

---

## 🧠 Tecnologias utilizadas

* Python 3
* SQLAlchemy
* SQLite
* VS Code

---

## 📁 Estrutura do projeto

```
sistema_estoque/
│
├── database/
│   └── database.py
│
├── models/
│   └── produto.py
│
├── services/
│   └── produto_service.py
│
├── main.py
└── README.md
```

---

## ⚙️ Como executar o projeto

### 1. Clonar o repositório

```bash
git clone https://github.com/seu-usuario/seu-repositorio.git
cd sistema_estoque
```

### 2. Criar ambiente virtual

```bash
python -m venv .venv
```

### 3. Ativar o ambiente virtual

**Windows (PowerShell):**

```bash
.venv\Scripts\activate
```

**Linux / Mac:**

```bash
source .venv/bin/activate
```

### 4. Instalar dependências

```bash
pip install sqlalchemy
```

### 5. Executar o sistema

```bash
python main.py
```

---

## 🗄️ Banco de dados

O sistema utiliza SQLite, e o banco é criado automaticamente ao rodar o projeto:

```
meubanco.db
```

---

## 🧩 Exemplo de uso

```
1 - Listar produtos
2 - Cadastrar produto
3 - Atualizar produto
4 - Remover produto
0 - Sair
```

---

## ⚠️ Observações

* O projeto não utiliza interface gráfica (CLI - terminal)
* Ideal para fins de estudo e prática de:

  * CRUD
  * SQLAlchemy
  * Organização de projeto

---

## 📈 Melhorias futuras

* 🔐 Validação mais robusta de entradas
* 🌐 API com FastAPI
* 🖥️ Interface gráfica
* 📊 Relatórios de estoque

---

## 👨‍💻 Autor

Felippe do Nascimento Camargo

---

## 📄 Licença

Este projeto é livre para uso educacional.
