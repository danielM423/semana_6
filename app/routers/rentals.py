from fastapi import APIRouter

router = APIRouter(prefix="/rentals", tags=["Rentals"])

# Datos de ejemplo
fake_rentals = [
    {"id": 1, "cliente": "Juan", "auto": "Toyota Corolla", "dias": 3},
    {"id": 2, "cliente": "María", "auto": "Mazda CX-5", "dias": 5}
]

@router.get("/")
def listar_rentas():
    return fake_rentals
