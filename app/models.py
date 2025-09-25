from sqlalchemy import Column, Integer, String, Date, ForeignKey, Float
from app.database import Base

class Usuario(Base):
    __tablename__ = "usuarios"
    id = Column(Integer, primary_key=True, index=True)
    username = Column(String, unique=True, index=True)
    email = Column(String, unique=True, index=True)
    password = Column(String)

class Vehiculo(Base):
    __tablename__ = "vehiculos"
    id = Column(Integer, primary_key=True, index=True)
    marca = Column(String, index=True)
    modelo = Column(String)
    precio_dia = Column(Float)

class Renta(Base):
    __tablename__ = "rentas"
    id = Column(Integer, primary_key=True, index=True)
    vehiculo_id = Column(Integer, ForeignKey("vehiculos.id"))
    cliente_id = Column(Integer, ForeignKey("usuarios.id"))
    fecha_inicio = Column(Date)
    fecha_fin = Column(Date)
    precio_total = Column(Float)
