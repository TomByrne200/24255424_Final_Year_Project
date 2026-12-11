"""Appointment endpoints."""
from fastapi import APIRouter, Depends
from sqlalchemy import select
from sqlalchemy.orm import Session

from app.database import get_db
from app.models import Appointment, User
from app.schemas import AppointmentOut
from app.security import get_current_user

router = APIRouter(prefix="/appointments", tags=["appointments"])


@router.get("", response_model=list[AppointmentOut])
def list_appointments(db: Session = Depends(get_db), _: User = Depends(get_current_user)):
    return db.scalars(select(Appointment).order_by(Appointment.start_time)).all()
