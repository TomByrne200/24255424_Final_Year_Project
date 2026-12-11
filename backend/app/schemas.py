"""Request and response shapes for the API (Pydantic v2)."""
from datetime import date, datetime

from pydantic import BaseModel, ConfigDict


class LoginRequest(BaseModel):
    username: str
    password: str


class LoginResponse(BaseModel):
    access_token: str
    token_type: str = "bearer"
    full_name: str
    role: str


class UserOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    username: str
    full_name: str
    role: str


class PatientSummary(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    ihi: str
    first_name: str
    last_name: str
    date_of_birth: date
    town: str
    county: str
    has_medical_card: bool


class PatientDetail(PatientSummary):
    sex: str
    phone: str
    address_line: str
    clinical_notes: str


class AppointmentOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    patient_id: int
    clinician_id: int
    start_time: datetime
    reason: str
    status: str
