from fastapi import FastAPI
from app.database import Base, engine
from app.routers import rentals

# Crear tablas al iniciar
Base.metadata.create_all(bind=engine)

app = FastAPI(title="Rent a Car API")

# Incluir routers
app.include_router(rentals.router)
