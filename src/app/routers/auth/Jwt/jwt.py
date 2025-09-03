from datetime import datetime, timedelta
from jose import jwt
import os
from dotenv import load_dotenv

load_dotenv()

# ✅ Carrega variáveis diretamente aqui
SECRET_KEY = os.getenv("SECRET_KEY", "chave-secreta-padrao-desenvolvimento")
ALGORITMO = os.getenv("ALGORITHM", "HS256")
ACCESS_TOKEN_EXPIRE_MINUTES = int(os.getenv("ACCESS_TOKEN_EXPIRE_MINUTES", "30"))
REFRESH_TOKEN_EXPIRE_DAYS = int(os.getenv("REFRESH_TOKEN_EXPIRE_DAYS", "7"))

def _criar_token(usuario_id: int, expiracao: timedelta, token_type: str) -> str:
    """Função interna para criação de tokens"""
    if not SECRET_KEY:
        raise ValueError("SECRET_KEY não configurada")
    
    payload = {
        "sub": str(usuario_id),
        "exp": datetime.utcnow() + expiracao,
        "iat": datetime.utcnow(),
        "type": token_type
    }
    return jwt.encode(payload, SECRET_KEY, algorithm=ALGORITMO)

def criar_access_token(usuario_id: int) -> str:
    """Cria access token com expiração padrão"""
    return _criar_token(
        usuario_id, 
        timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES),
        "access"
    )

def criar_refresh_token(usuario_id: int) -> str:
    """Cria refresh token com expiração de 7 dias"""
    return _criar_token(
        usuario_id, 
        timedelta(days=REFRESH_TOKEN_EXPIRE_DAYS),
        "refresh"
    )