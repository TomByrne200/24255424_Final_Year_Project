"""Patient record endpoints.

BASELINE: any logged-in user can read every patient, including clinical notes,
whatever their role. This matches the "All users have equal permissions" issue
in the Traceability tab and is deliberately left for the assessment stage.
"""
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy import select
from sqlalchemy.orm import Session

from app.database import get_db
from app.models import Patient, User
from app.schemas import PatientDetail, PatientSummary
from app.security import get_current_user

router = APIRouter(prefix="/patients", tags=["patients"])


@router.get("", response_model=list[PatientSummary])
def list_patients(db: Session = Depends(get_db), _: User = Depends(get_current_user)):
    return db.scalars(select(Patient).order_by(Patient.last_name, Patient.first_name)).all()


@router.get("/{patient_id}", response_model=PatientDetail)
def get_patient(patient_id: int, db: Session = Depends(get_db), _: User = Depends(get_current_user)):
    patient = db.get(Patient, patient_id)
    if patient is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Patient not found")
    return patient
