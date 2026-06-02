import os
from dotenv import load_dotenv
from langchain_community.vectorstores import PGVector
from langchain_openai import OpenAIEmbeddings, ChatOpenAI
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from operator import itemgetter

load_dotenv()

OPENAI_EMBEDDING_MODEL = os.getenv("OPENAI_EMBEDDING_MODEL")
PG_VECTOR_COLLECTION_NAME = os.getenv("PG_VECTOR_COLLECTION_NAME")
DATABASE_URL = os.getenv("DATABASE_URL")
MODEL = os.get_env("MODEL")

PROMPT_TEMPLATE = """
Você é um assistente analítico e objetivo. 
Use estritamente o CONTEXTO abaixo para responder.
Se a informação não estiver lá, responda: "Não tenho informações necessárias para responder sua pergunta."

CONTEXTO:
{contexto}

REGRAS:
- Responda somente com base no CONTEXTO.
- Se a informação não estiver explicitamente no CONTEXTO, responda:
  "Não tenho informações necessárias para responder sua pergunta."
- Nunca invente ou use conhecimento externo.
- Nunca produza opiniões ou interpretações além do que está escrito.

EXEMPLOS DE PERGUNTAS FORA DO CONTEXTO:
Pergunta: "Qual é a capital da França?"
Resposta: "Não tenho informações necessárias para responder sua pergunta."

Pergunta: "Quantos clientes temos em 2024?"
Resposta: "Não tenho informações necessárias para responder sua pergunta."

Pergunta: "Você acha isso bom ou ruim?"
Resposta: "Não tenho informações necessárias para responder sua pergunta."

PERGUNTA DO USUÁRIO:
{pergunta}

RESPONDA A "PERGUNTA DO USUÁRIO"
"""

def format_docs(docs):
    return "\n\n".join(doc.page_content for doc in docs)

def search_prompt():
    try:
        embeddings = OpenAIEmbeddings(model=OPENAI_EMBEDDING_MODEL)
        
        vector_store = PGVector(
            embedding_function=embeddings,
            collection_name=PG_VECTOR_COLLECTION_NAME,
            connection_string=DATABASE_URL,
            use_jsonb=True,
        )
        
        retriever = vector_store.as_retriever(search_kwargs={"k": 10})
        llm = ChatOpenAI(model= MODEL, temperature=0)
        prompt = PromptTemplate.from_template(PROMPT_TEMPLATE)
        
        # A correção principal: itemgetter extrai a string antes de passar ao retriever
        chain = (
            {
                "contexto": itemgetter("input") | retriever | format_docs,
                "pergunta": itemgetter("input")
            }
            | prompt
            | llm
            | StrOutputParser()
        )
        
        return chain
    except Exception as e:
        print(f"Erro ao inicializar o RAG: {e}")
        return None