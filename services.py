from sqlalchemy.orm import Session
from typing import Optional, Any

from model import PatientModel
from schemas import PatientBase

def reponse(status_code:int, message:str, data: Any = None, error: Optional[Any]=None):
    return {
        "status_code":status_code,
        "message":message,
        "data":data,
        "error":error
    }

def get_all_patients_services(db:Session):
    list_patients= db.query(PatientModel).all()
    return list_patients

def get_patients_by_insurance_services(db:Session, insurance_type:str):
    list_patients = db.query(PatientModel).filter(PatientModel.isurance_type.like(f"%{insurance_type}%")).all()
    return list_patients
    

def get_patients_by_id_services(db:Session, id:int):
    patient = db.query(PatientModel).filter(PatientModel.id == id).first()
    return patient

def create_patient_services(db:Session, new_patient:PatientBase):
    patient = PatientModel(**new_patient.model_dump())
    db.add(patient)
    db.commit()
    db.refresh(patient)
    return patient

def update_patient_services(db:Session, id:int, update_patient:PatientBase):
    patient = get_patients_by_id_services(db,id)
    if patient:
        for key,value in update_patient.model_dump().items():
            setattr(patient,key,value)
        db.commit()
        db.refresh(patient)
        return patient
    return patient

def delete_patient_services(db:Session, id:int):
    patient = db.query(PatientModel).filter(PatientModel.id == id).first()
    if patient:
        db.delete(patient)
        db.commit()
        return patient
    return patient