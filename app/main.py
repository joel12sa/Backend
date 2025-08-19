from fastapi import FastAPI
from app.db.conexion.connection import Base, engine
from fastapi.middleware.cors import CORSMiddleware
from app.api import login_router

Base.metadata.create_all(bind=engine)

app = FastAPI()

app.include_router(login_router.router)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Cambia por tu dominio para seguridad
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)