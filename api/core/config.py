import os
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, DeclarativeBase
from dotenv import load_dotenv

load_dotenv()

def _requerida(nombre: str) -> str:
    """Lee una variable obligatoria; sin ella la app no arranca (evita contraseñas por defecto)."""
    valor = os.getenv(nombre)
    if not valor:
        raise RuntimeError(f"Falta la variable {nombre}. Créala en el .env (ver .env.example).")
    return valor


DATABASE_URL = _requerida("DATABASE_URL")
SECRET_KEY   = _requerida("SECRET_KEY")
ALGORITHM    = "HS256"
TOKEN_EXPIRE_MINUTES = 480   # 8 horas

UPLOAD_DIR = os.getenv("UPLOAD_DIR", "/uploads")

# Límites de subida
MAX_SUBIDA_MB      = int(os.getenv("MAX_SUBIDA_MB", "100"))       # tamaño máximo por archivo
MAX_SUBIDA_BYTES   = MAX_SUBIDA_MB * 1024 * 1024
SUBIDAS_POR_MINUTO = int(os.getenv("SUBIDAS_POR_MINUTO", "25"))   # por usuario

# Límite de intentos de login
LOGIN_INTENTOS_POR_MINUTO = int(os.getenv("LOGIN_INTENTOS_POR_MINUTO", "10"))  # por email

engine = create_engine(DATABASE_URL)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

class Base(DeclarativeBase):
    pass

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
