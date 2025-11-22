from fastapi import FastAPI
from .routes import post_routes

app = FastAPI(
    title="API de Posts",
    description="Una API simple para manejar posts",
    version="1.0.0",
)

app.include_router(post_routes.router)

@app.get("/")
async def root():
    return {"message": "¡Bienvenido a la API de Posts!"}
