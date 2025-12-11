from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from dotenv import load_dotenv
import os
import logging

# Evitar logs detalhados de SQL
logging.getLogger('sqlalchemy.engine').setLevel(logging.WARNING)

# Carregar variáveis do arquivo .env
load_dotenv()

# Ler dados do banco do .env
DB_USER = os.getenv("DB_USER")
DB_PASSWORD = os.getenv("DB_PASSWORD")
DB_HOST = os.getenv("DB_HOST")
DB_NAME = os.getenv("DB_NAME")

# Criar URL de conexão
DATABASE_URL = f"mysql+mysqlconnector://{DB_USER}:{DB_PASSWORD}@{DB_HOST}/{DB_NAME}"

# Criar engine e sessão
engine = create_engine(DATABASE_URL, echo=False, isolation_level="AUTOCOMMIT")
SessionLocal = sessionmaker(bind=engine)
