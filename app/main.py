from fastapi import FastAPI
from app.api.routes import auth
from app.middleware.logging import LoggingMiddleware

app = FastAPI(title="FastAPI Auth Middleware Example")

app.include_router(auth.router, prefix="/auth", tags=["Auth"])

# Add middleware
app.add_middleware(LoggingMiddleware)
