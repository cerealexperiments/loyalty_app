from fastapi import APIRouter
from app.api.endpoints import auth, users, organizations, suppliers, loyalty_cards, employees, transactions, trailers

api_router = APIRouter(prefix="/api/v1")

api_router.include_router(auth.router)
api_router.include_router(users.router)
api_router.include_router(organizations.router)
api_router.include_router(suppliers.router)
api_router.include_router(loyalty_cards.router)
api_router.include_router(employees.router)
api_router.include_router(transactions.router)
api_router.include_router(trailers.router)
