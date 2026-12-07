from fastapi import FastAPI
from passlib.context import CryptContext
from dotenv import load_dotenv
import os

load_dotenv() # Carrega todas as variáveis de ambiente
SECRET_KEY = os.getenv("SECRET_KEY")
ALGORITHM = os.getenv("ALGORITHM")
ACCESS_TOKEN_EXPIRES_MINUTES = int(os.getenv("ACCESS_TOKEN_EXPIRES_MINUTES","30"))

CRYPT_CONTEXT = CryptContext(schemes=["bcrypt"],deprecated="auto")

app = FastAPI()

from auth_routes import auth_router
from order_routes import orders_router

# Rotas
app.include_router(auth_router) # http://127.0.0.1:8000/auth
app.include_router(orders_router) # http://127.0.0.1:8000/orders