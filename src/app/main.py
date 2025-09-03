from fastapi import FastAPI


app = FastAPI()
from .routers import public_router
app.include_router(public_router)