from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.database import create_db_and_tables
from app.routes import returns, drivers, auth

app = FastAPI(
    title="Tàpick API",
    description="Backend for the Tàpick return service",
    version="0.1.0"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Tighten this before production
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.on_event("startup")
def on_startup():
    create_db_and_tables()

app.include_router(auth.router, prefix="/auth", tags=["Auth"])
app.include_router(returns.router, prefix="/returns", tags=["Returns"])
app.include_router(drivers.router, prefix="/drivers", tags=["Drivers"])

@app.get("/")
def root():
    return {"status": "Tàpick API is running"}
