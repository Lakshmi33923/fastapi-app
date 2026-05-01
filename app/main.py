from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session
from app.database import SessionLocal
from app.models import Employee

app = FastAPI()

# DB session
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

# Health check
@app.get("/health")
def health():
    return {"status": "OK"}

# GET ALL
@app.get("/fastapi/employees")
def get_all(db: Session = Depends(get_db)):

    data = db.query(Employee).all()

    return {
        "status": "success",
        "data": data
    }

# GET BY NAME
@app.get("/fastapi/employee/{name}")
def get_by_name(name: str, db: Session = Depends(get_db)):

    emp = db.query(Employee).filter(Employee.name == name).first()

    if not emp:
        raise HTTPException(status_code=404, detail="Employee not found")

    return {
        "status": "success",
        "data": emp
    }