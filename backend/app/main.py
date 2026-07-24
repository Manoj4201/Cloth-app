from fastapi import FastAPI
from app.core.database import Base, engine
from app.models.product import Product
from fastapi.middleware.cors import CORSMiddleware

from app.api.router import api_router

Base.metadata.create_all(bind=engine)
app = FastAPI(
    title="Clothing Retail API",
    version="1.0.0",
) 


app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(api_router)


@app.get("/health")
def health():
    return {"status": "ok"}
