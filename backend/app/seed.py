"""Load synthetic roles, staff, patients and appointments into the database.

Run inside Docker:   docker compose exec backend python -m app.seed
Run locally:         python -m app.seed

Running it again wipes and reloads the data, so tests always start from the same state.
"""
import os
from datetime import date

from sqlalchemy import select

from app import models
from app.database import Base, SessionLocal, engine
from app.security import hash_password
from app.synthetic import ROLES, STAFF, generate_appointments, generate_patients


def seed() -> None:
    password = os.getenv("SEED_PASSWORD", "changeme")

    Base.metadata.drop_all(bind=engine)
    Base.metadata.create_all(bind=engine)

    with SessionLocal() as db:
        roles = {name: models.Role(name=name, description=desc) for name, desc in ROLES}
        db.add_all(roles.values())
        db.flush()

        # BASELINE: every demo account shares one password. Assess this as a finding.
        db.add_all(
            models.User(username=username, full_name=full_name, role=roles[role],
                        password_hash=hash_password(password))
            for username, full_name, role in STAFF
        )
        db.add_all(models.Patient(**p) for p in generate_patients())
        db.flush()

        patient_ids = list(db.scalars(select(models.Patient.id)))
        clinician_ids = list(db.scalars(
            select(models.User.id).join(models.Role).where(models.Role.name.in_(["gp", "nurse"]))
        ))
        db.add_all(models.Appointment(**a)
                   for a in generate_appointments(patient_ids, clinician_ids, start=date.today()))
        db.commit()

        print(f"Seeded {len(ROLES)} roles, {len(STAFF)} staff, {len(patient_ids)} patients.")


if __name__ == "__main__":
    seed()
