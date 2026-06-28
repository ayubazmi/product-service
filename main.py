from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from .database import Base, engine
from .routes import product_router, category_router

Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="ShopFlow — Product Service",
    description="Product catalog, categories, and stock management",
    version="1.0.0",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(product_router)
app.include_router(category_router)


@app.get("/health")
def health():
    return {"status": "healthy", "service": "product-service"}
