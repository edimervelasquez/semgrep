from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from sqlalchemy import create_engine, Column, Integer, String
from sqlalchemy.orm import sessionmaker, declarative_base

engine = create_engine("mysql+pymysql://root:123456@localhost:3306/colombia")
SessionLocal = sessionmaker(bind=engine)
Base = declarative_base()
app = FastAPI()
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_methods=["*"],
    allow_headers=["*"],
)


class Ciudad(Base):
    __tablename__ = "ciudades"
    id = Column(Integer, primary_key=True)
    nombre = Column(String(100))


class CiudadIn(BaseModel):
    nombre: str


@app.post("/ciudades")
def crear(data: CiudadIn):
    db = SessionLocal()
    db.add(Ciudad(nombre=data.nombre))
    db.commit()
    db.close()
    return {"ok": data.nombre}