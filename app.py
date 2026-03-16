from fastapi import FastAPI
from products import router as products_router
from auth import router as auth_router
from header_utils import router as headers_router
from models import UserCreate

app = FastAPI(title="Контрольная работа №2")

app.include_router(products_router)
app.include_router(auth_router, prefix="/auth")
app.include_router(headers_router)

@app.post("/create_user", response_model=UserCreate)
async def create_user(user: UserCreate):
    return user

@app.get("/")
async def root():
    return {"message": "Сервер работает!"}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="127.0.0.1", port=8000, reload=True)
