from sqlalchemy import create_engine
from dotenv import load_dotenv, find_dotenv
import os

# 🔹 1. Carrega o arquivo .env (de forma segura)
load_dotenv(find_dotenv())

# 🔹 2. Lê as variáveis
DB_HOST = os.getenv("DB_HOST")
DB_PORT = os.getenv("DB_PORT")
DB_NAME = os.getenv("DB_NAME")
DB_USER = os.getenv("DB_USER")
DB_PASS = os.getenv("DB_PASS")

# 🔹 3. (Teste temporário para depuração)
print("DB_HOST:", DB_HOST)
print("DB_PORT:", DB_PORT)
print("DB_NAME:", DB_NAME)
print("DB_USER:", DB_USER)

# 🔹 4. Cria o engine (conexão)
DATABASE_URL = f"postgresql+psycopg2://{DB_USER}:{DB_PASS}@{DB_HOST}:{DB_PORT}/{DB_NAME}"
engine = create_engine(DATABASE_URL)
