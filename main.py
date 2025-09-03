from fastapi import FastAPI, Depends
from sqlalchemy.orm import Session
import models, schemas, database

models.Base.metadata.create_all(bind=database.engine)
app  = FastAPI()

def get_db():
    db = database.SessionLocal()
    try:
        yield db
    finally:
        db.close()

@app.get('/')
def home():
    return {'message': 'FastAPI is working!'}
    
@app.post("/patients/", response_model=schemas.Patient)
def create_patient(patient: schemas.PatientCreate, db : Session = Depends(get_db)):
    db_patient = models.Patient(name=patient.name, age=patient.age, diagnosis=patient.diagnosis)
    db.add(db_patient)
    db.commit()
    db.refresh(db_patient)
    return db_patient

@app.get("/patients", response_model=list[schemas.Patient])
def list_patients(db: Session = Depends(get_db)):
    return db.query(models.Patient).all()
