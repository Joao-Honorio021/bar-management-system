from fastapi import APIRouter, Depends, HTTPException
from app.routers.depends.depends import get_db
from app.schemas.schemas import Funcionario
from passlib.context import CryptContext

public_router = APIRouter(prefix="/cadastro", tags=["Cadastro"])
bcrypt_context = CryptContext(schemes=["bcrypt"], deprecated="auto")


@public_router.post("/funcionario")
async def cadastro(funcionario_schema: Funcionario.Create, db=Depends(get_db)):

    conexao, cursor = db


    cursor.execute("SELECT * FROM funcionario WHERE email = %s", (funcionario_schema.email,))
    if cursor.fetchone():
        raise HTTPException(status_code=400, detail="E-mail do funcionário já cadastrado")


    senha_criptografada = bcrypt_context.hash(funcionario_schema.senha)


    comando = '''
        INSERT INTO funcionario (nome, email, senha)
        VALUES (%s, %s, %s)
    '''
    valor = (funcionario_schema.nome, funcionario_schema.email, senha_criptografada)
    cursor.execute(comando, valor)
    conexao.commit()

    return {"mensagem": f"Funcionário cadastrado com sucesso: {funcionario_schema.email}"}