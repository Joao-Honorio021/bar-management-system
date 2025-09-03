from fastapi import APIRouter, Depends, HTTPException, status
from routers.depends.depends import get_db
from schemas.schemas import Funcionario_Login
from passlib.context import CryptContext
from routers.auth.Jwt.jwt import criar_access_token, criar_refresh_token
from datetime import timedelta
from typing import Dict, Any, Tuple
import logging

# Configuração de logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

bcrypt_context = CryptContext(schemes=["bcrypt"], deprecated="auto")
login_router = APIRouter(prefix="/login", tags=["Login"])

def autenticar_funcionario(email: str, senha: str, db: Tuple) -> Dict[str, Any]:
    
    try:
        conexao, cursor = db
        
   
        cursor.execute(
            "SELECT id_funcionario, nome, email, senha FROM Funcionario WHERE email = %s", 
            (email,)
        )
        usuario = cursor.fetchone()
        
        if not usuario:
            logger.warning(f"Tentativa de login com email não encontrado: {email}")
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Credenciais inválidas"
            )
        
    
       
        
     
        if not bcrypt_context.verify(senha, usuario['senha']):
            logger.warning(f"Senha incorreta para o email: {email}")
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Credenciais inválidas"
            )
        
 
        usuario_retorno = {
            'id_funcionario': usuario['id_funcionario'],
            'nome': usuario['nome'],
            'email': usuario['email']
        }
        
        logger.info(f"Login bem-sucedido para: {email}")
        return usuario_retorno
        
    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Erro durante autenticação: {str(e)}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Erro interno no servidor"
        )
def autenticar(email: str, senha: str, db: Tuple) -> Dict[str, Any]:
    
    try:
        conexao, cursor = db
        
   
        cursor.execute(
            "SELECT id_cliente, nome, email, senha FROM cliente WHERE email = %s", 
            (email,)
        )
        usuario = cursor.fetchone()
        
        if not usuario:
            logger.warning(f"Tentativa de login com email não encontrado: {email}")
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Credenciais inválidas"
            )
        
    
       
        
     
        if not bcrypt_context.verify(senha, usuario['senha']):
            logger.warning(f"Senha incorreta para o email: {email}")
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Credenciais inválidas"
            )
        
 
        usuario_retorno = {
            'id_cliente': usuario['id_cliente'],
            'nome': usuario['nome'],
            'email': usuario['email']
        }
        
        logger.info(f"Login bem-sucedido para: {email}")
        return usuario_retorno
        
    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Erro durante autenticação: {str(e)}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Erro interno no servidor"
        )
@login_router.post(
    "/cliente",
    response_model=Dict[str, str],
    status_code=status.HTTP_200_OK,
    summary="Login de cliente",
    description="Autentica um cliente e retorna tokens JWT")
async def login_cliente(
    cliente: Funcionario_Login, 
    db: Tuple = Depends(get_db)
) -> Dict[str, str]:
   
    try:
  
        usuario = autenticar(cliente.email, cliente.senha, db)
        
        
        access_token = criar_access_token(usuario['id_cliente'])
        refresh_token = criar_refresh_token(usuario['id_cliente'])
    
        logger.info(f"Tokens gerados para usuário ID: {usuario['id_cliente']}")
        
        return {
            "access_token": access_token,
            "token_type": "Bearer",
            "refresh_token": refresh_token,
            "user_id": str(usuario['id_cliente']),
            "user_name": usuario['nome']
        }
        
    except HTTPException:
      
        raise
    except Exception as e:
        logger.error(f"Erro durante autenticação: {str(e)}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Erro interno no servidor"
        )   

@login_router.post(
    "/funcionario",
    response_model=Dict[str, str],
    status_code=status.HTTP_200_OK,
    summary="Login de funcionário",
    description="Autentica um funcionário e retorna tokens JWT"
)
async def login_funcionario(
    funcionario: Funcionario_Login, 
    db: Tuple = Depends(get_db)
) -> Dict[str, str]:
   
    try:
  
        usuario = autenticar_funcionario(funcionario.email, funcionario.senha, db)
        
        
        access_token = criar_access_token(usuario['id_funcionario'])
        refresh_token = criar_refresh_token(usuario['id_funcionario'])
    
        logger.info(f"Tokens gerados para usuário ID: {usuario['id_funcionario']}")
        
        return {
            "access_token": access_token,
            "token_type": "Bearer",
            "refresh_token": refresh_token,
            "user_id": str(usuario['id_funcionario']),
            "user_name": usuario['nome']
        }
        
    except HTTPException:
      
        raise
    except Exception as e:
        logger.error(f"Erro inesperado no login: {str(e)}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Erro interno no processamento do login"
        )


@login_router.post(
    "/refresh",
    response_model=Dict[str, str],
    summary="Refresh token",
    description="Gera um novo access token usando o refresh token"
)
async def refresh_token(
    refresh_token: str,
    db: Tuple = Depends(get_db)
) -> Dict[str, str]:

    raise HTTPException(
        status_code=status.HTTP_501_NOT_IMPLEMENTED,
        detail="Endpoint em desenvolvimento"
    )