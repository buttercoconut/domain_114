"""FastAPI application entry point."""

from fastapi import FastAPI
from .routes import user, insurance_product, policy, claim

app = FastAPI(title="Travel Insurance API")

# Include routers
app.include_router(user.router, prefix="/users", tags=["users"])
app.include_router(insurance_product.router, prefix="/products", tags=["products"])
app.include_router(policy.router, prefix="/policies", tags=["policies"])
app.include_router(claim.router, prefix="/claims", tags=["claims"])

# Root endpoint
@app.get("/")
async def read_root():
    return {"message": "Welcome to Travel Insurance API"}
