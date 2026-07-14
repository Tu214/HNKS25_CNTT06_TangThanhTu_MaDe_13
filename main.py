from fastapi import FastAPI,Depends
from sqlalchemy.orm import Session

from database import get_db,engine,Base
from schemas import PatientBase
from services import (
    get_all_patients_services,
    get_patients_by_insurance_services,
    get_patients_by_id_services,
    create_patient_services,
    delete_patient_services,
    update_patient_services,
    reponse
)

Base.metadata.create_all(bind=engine)

app = FastAPI()

@app.get("/")
def api_test():
    return {"API đang chạy"}

@app.get("/patients")
def get_all_patients(db: Session = Depends(get_db)):
    list_patient = get_all_patients_services(db)    
    return reponse(200,"danh sách bệnh nhân", list_patient)

@app.get("/patients/search/{insurance_type}")
def get_patients_by_insurance(insurance_type:str, db: Session = Depends(get_db)):
    list_patient = get_patients_by_insurance_services(db,insurance_type)
    if list_patient is None:
        return reponse(400,"danh sách bệnh nhân đang trống", list_patient)
    return reponse(200,"danh sách bệnh nhân", list_patient)

@app.get("/patients/{id}")
def get_patients_by_id(id:int, db: Session = Depends(get_db)):
    patient = get_patients_by_id_services(db, id)
    if patient is None:
        return reponse(404,"không tìm thấy bệnh nhân", patient, "Not Found")
    return reponse(200,"tìm thấy bệnh nhân", patient)

@app.post("/patients")
def create_patient(new_patient:PatientBase, db: Session = Depends(get_db)):
    patient= create_patient_services(db, new_patient)
    return reponse(201,"tạo mới bệnh nhân thành công", patient)

@app.put("/patients/{id}")
def update_patient(update_patient:PatientBase,id:int, db: Session = Depends(get_db)):
    patient = update_patient_services(db,id,update_patient)
    return reponse(200,"cập nhật bệnh nhân thành công", patient)
    
@app.delete("/patients")
def delete_patient(id:int, db: Session = Depends(get_db)):
    patient = delete_patient_services(db, id)
    return reponse(200,"xoá bệnh nhân thành công", patient)
