import json
from fastapi import Depends
from app.core.redis import redis_client
from fastapi import APIRouter
from app.core.database import get_db
from sqlalchemy.orm import Session
from app.models.product import Product

CACHE_KEY = "products:list"

# router = APIRouter()
# @router.get("/")
def get_products(db: Session = Depends(get_db)):
    
    print("✅ running")
    cached = redis_client.get(CACHE_KEY)

    if cached:
        print("✅ Redis Cache HIT")
        return json.loads(cached)
    print("❌ Redis Cache MISS")
    products = db.query(Product).all()
    print('products:',products)
    redis_client.set(
        "products:list",
        json.dumps(result),
        ex=300
    )

    print("💾 Stored in Redis")
    result = [
        {"id": p.id , "name": p.name, "price": float(p.price), "stock": p.stock}
        for p in products
    ]
   
    redis_client.set(CACHE_KEY, json.dumps(result), ex=300)

    return result
