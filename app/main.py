from fastapi import FastAPI, Depends
from sqlalchemy.orm import Session
from .database import engine, SessionLocal
import app.models as models
from .models import User

# models.Base.metadata.create_all(bind=engine)

app = FastAPI()

# Dependency untuk session DB
# def get_db():
#     db = SessionLocal()
#     try:
#         yield db
#     finally:
#         db.close()

@app.get("/")
def home():
    return {"message": "Hello from FastAPI + PostgreSQL on Docker!"}

# Endpoint untuk tambah user
# @app.post("/users")
# def create_user(name: str, email: str, db: Session = Depends(get_db)):
#     new_user = User(name=name, email=email)
#     db.add(new_user)
#     db.commit()
#     db.refresh(new_user)
#     return new_user
