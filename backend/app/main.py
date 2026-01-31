from fastapi import FastAPI
from app.api.auth import router as auth_router
from app.api import products


app = FastAPI()

app.include_router(auth_router)
app.include_router(products.router)


@app.get("/")
def root():
    return {"status": "Backend running"}
