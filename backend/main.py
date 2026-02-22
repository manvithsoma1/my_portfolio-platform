from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from api.projects import router as project_router
from db.session import engine, Base

# Create tables (Simulating migrations for now)
Base.metadata.create_all(bind=engine)

app = FastAPI(title="Data Science Portfolio API", version="1.0.0")

# Configure CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(project_router)

@app.get("/")
async def root():
    return {"message": "Welcome to the Data Science Portfolio API"}

