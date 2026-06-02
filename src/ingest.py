import os
from dotenv import load_dotenv
from langchain_openai import OpenAIEmbeddings
from langchain_community.document_loaders import PyPDFLoader
from langchain_community.vectorstores import PGVector
from langchain_text_splitters import RecursiveCharacterTextSplitter
from sqlalchemy import create_engine, text

load_dotenv()

PDF_PATH = os.getenv("PDF_PATH")
OPENAI_EMBEDDING_MODEL = os.getenv("OPENAI_EMBEDDING_MODEL")
PG_VECTOR_COLLECTION_NAME = os.getenv("PG_VECTOR_COLLECTION_NAME")
DATABASE_URL = os.getenv("DATABASE_URL")

def fix_database_schema():
    """Adiciona a coluna custom_id se a tabela já existir."""
    engine = create_engine(DATABASE_URL)
    with engine.connect() as conn:
        # Verificamos se a tabela existe antes de tentar o ALTER
        check_table = conn.execute(text(
            "SELECT EXISTS (SELECT FROM information_schema.tables WHERE table_name = 'langchain_pg_embedding');"
        )).scalar()
        
        if check_table:
            print("Tabela encontrada. Verificando integridade das colunas...")
            conn.execute(text("ALTER TABLE langchain_pg_embedding ADD COLUMN IF NOT EXISTS custom_id VARCHAR;"))
            conn.commit()
        else:
            print("Tabela ainda não existe. O LangChain a criará no próximo passo.")

def ingest_pdf():
    # 1. Carregar e dividir o PDF
    loader = PyPDFLoader(PDF_PATH)
    docs = loader.load()
    
    text_splitter = RecursiveCharacterTextSplitter(
        chunk_size=1000, 
        chunk_overlap=150
    )
    all_splits = text_splitter.split_documents(docs)

    # 2. Gerar embeddings
    embeddings = OpenAIEmbeddings(model=OPENAI_EMBEDDING_MODEL)
    
    # 3. Tentar a ingestão (isso cria as tabelas automaticamente se não existirem)
    print("Iniciando ingestão de documentos...")
    vector_store = PGVector.from_documents(
        documents=all_splits,
        embedding=embeddings,
        collection_name=PG_VECTOR_COLLECTION_NAME,
        connection_string=DATABASE_URL,
        use_jsonb=True
    )

    # 4. Agora que as tabelas garantidamente existem, aplicamos o patch da coluna
    # Isso evita o erro UndefinedTable e previne erros futuros no search.py
    fix_database_schema()
    
    print("Ingestão e correção de esquema concluídas com sucesso.")
    return vector_store

if __name__ == "__main__":
    ingest_pdf()