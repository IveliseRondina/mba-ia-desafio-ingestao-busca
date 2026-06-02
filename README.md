# Desafio MBA Engenharia de Software com IA - Full Cycle

### 🤖 RAG System: LangChain + PostgreSQL (PGVector)

Este repositório contém uma implementação robusta de **Retrieval-Augmented Generation (RAG)**. O sistema é capaz de ler arquivos PDF, processar o texto em fragmentos semânticos, armazená-los em um banco de dados vetorial PostgreSQL e responder perguntas utilizando modelos da OpenAI com base estritamente no contexto fornecido.

---

## 🚀 Diferenciais Técnicos

* **LCEL (LangChain Expression Language):** Cadeia de execução otimizada e modular.
* **Auto-Schema Fix:** Script de ingestão que corrige automaticamente divergências de colunas (`custom_id`) no PGVector.
* **Strict Prompting:** Configuração de prompt para evitar alucinações da LLM.

---

## 🛠️ Tecnologias

* **Python 3.9+**
* **LangChain:** Framework principal.
* **PostgreSQL + PGVector:** Banco de dados vetorial.
* **OpenAI GPT-4o-mini:** LLM para respostas.
* **OpenAI Text-Embedding-3-small:** Geração de vetores.

---

## 📋 Pré-requisitos

1. **PostgreSQL com PGVector:** Certifique-se de que seu banco possua a extensão instalada.
```sql
CREATE EXTENSION IF NOT EXISTS vector;

```


2. **OpenAI API Key:** Necessária para embeddings e geração de texto.

---

## ⚙️ Configuração (Ambiente Local)

### 1. Clonar o projeto

```bash
git clone https://github.com/seu-usuario/seu-repositorio.git
cd seu-repositorio

```

### 2. Instalar dependências

```bash
pip install -r requirements.txt

```

### 3. Configurar variáveis de ambiente

Crie um arquivo `.env` na raiz do projeto:

```env
OPENAI_API_KEY=sua_chave_aqui
DATABASE_URL=postgresql+psycopg://usuario:senha@localhost:5432/nome_do_banco
OPENAI_EMBEDDING_MODEL=text-embedding-3-small
PG_VECTOR_COLLECTION_NAME=rag_collection
PDF_PATH=documentos/seu_arquivo.pdf
MODEL=llm_model

```

---

## 📖 Fluxo de Uso

### 1. Subir o banco de dados:
``` 
docker compose up -d
```

### 2. Ingestão de Dados

O primeiro passo é processar o PDF e alimentar o banco de dados. O script também garantirá que a estrutura das tabelas SQL esteja correta.

```bash
python src/ingest.py

```

### 3. Chat Iterativo

Após a ingestão, você pode conversar com seus documentos através do terminal:

```bash
python src/chat.py

```

---

## 📁 Estrutura de Arquivos

* **`ingest.py`**: Script de ETL (Extração, Transformação e Carga) com patch de correção SQL.
* **`search.py`**: Core da lógica RAG, onde a chain de busca semântica é definida.
* **`chat.py`**: Interface CLI para interação em tempo real.
* **`.env`**: Arquivo de segredos (não versionar).

---


## 📄 Licença

Este projeto está licenciado sob a licença **MIT**.