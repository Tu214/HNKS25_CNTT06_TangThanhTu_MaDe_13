from pydantic import BaseModel

class PatientBase(BaseModel):
    full_name: str
    phone_number: str
    address: str
    isurance_type: str