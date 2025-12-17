from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from database import engine, Base
from routers import auth, profile, todos

# Create database tables
Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="FastAPI + Keycloak + Postgres",
    description="A starter template with authentication and database",
    version="1.0.0"
)

# CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include routers
app.include_router(auth.router)
app.include_router(profile.router)
app.include_router(todos.router)

@app.get("/")
async def root():
    return {
        "message": "FastAPI + Keycloak + Postgres Starter",
        "endpoints": {
            "docs": "/docs",
            "auth": "/auth/login",
            "profile": "/profile/me",
            "todos": "/todos"
        }
    }

@app.get("/health")
async def health_check():
    return {"status": "healthy"}