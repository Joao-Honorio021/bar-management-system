from fastapi import FastAPI
import os
from dotenv import load_dotenv

load_dotenv()


app = FastAPI()

from routers.public.cadastro import cadastro_router
from routers.public.login import login_router 
app.include_router(cadastro_router)
app.include_router(login_router)