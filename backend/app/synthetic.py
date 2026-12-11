"""Synthetic data generator for the simulated clinic.

Produces fictitious staff and patients only. No real person's data is used.
Uses a fixed random seed so every run produces the same data, which keeps
before-and-after security tests repeatable.

This module has no database or web dependencies, so it can be tested on its own.
"""
import random
from datetime import date, datetime, time, timedelta

ROLES = [
    ("gp", "General practitioner: full clinical access"),
    ("nurse", "Practice nurse: clinical access for nursing care"),
    ("receptionist", "Front desk: appointments and contact details"),
    ("practice_manager", "Practice manager: administration and reporting"),
    ("it_admin", "IT administrator: system administration"),
]

# (username, full name, role)
STAFF = [
    ("gp.murphy", "Dr Aoife Murphy", "gp"),
    ("gp.kelly", "Dr Cian Kelly", "gp"),
    ("nurse.byrne", "Siobhan Byrne", "nurse"),
    ("reception.walsh", "Niamh Walsh", "receptionist"),
    ("manager.ryan", "Declan Ryan", "practice_manager"),
    ("admin.doyle", "Ciara Doyle", "it_admin"),
]

FIRST_NAMES = {
    "female": ["Aisling", "Ciara", "Emma", "Grace", "Laoise", "Mary", "Niamh", "Orla", "Roisin", "Saoirse", "Sinead", "Una"],
    "male": ["Brian", "Cathal", "Conor", "Darragh", "Eoin", "Fionn", "Liam", "Oisin", "Padraig", "Ronan", "Sean", "Tadhg"],
}
LAST_NAMES = [
    "Brennan", "Byrne", "Collins", "Connolly", "Daly", "Dunne", "Farrell", "Fitzgerald", "Gallagher", "Healy",
    "Kavanagh", "Kennedy", "Lynch", "McCarthy", "Moore", "Nolan", "O'Brien", "O'Connor", "O'Neill", "Quinn",
]
# (town, county): a small clinic draws patients from its local area.
LOCALITIES = [
    ("Swords", "Dublin"), ("Malahide", "Dublin"), ("Balbriggan", "Dublin"), ("Skerries", "Dublin"),
    ("Drogheda", "Louth"), ("Ashbourne", "Meath"),
]
STREETS = ["Main Street", "Church Road", "Mill Lane", "Station Road", "Seaview Park", "Castle Avenue", "Green Lane"]
VISIT_REASONS = [
    "Blood pressure review", "Repeat prescription", "Chest infection", "Asthma review", "Vaccination",
    "Diabetes check-up", "Back pain", "Skin rash", "Medication review", "Smear test",
]
NOTE_TEMPLATES = [
    "Seen for {reason}. Advised follow-up in 4 weeks.",
    "{reason}. Observations within normal range. No change to treatment.",
    "Presented with {reason}. Plan discussed with patient.",
]


def generate_patients(count: int = 50, seed: int = 2026) -> list[dict]:
    rng = random.Random(seed)
    patients = []
    for i in range(1, count + 1):
        sex = rng.choice(["female", "male"])
        town, county = rng.choice(LOCALITIES)
        age_days = rng.randint(365 * 1, 365 * 90)
        note = rng.choice(NOTE_TEMPLATES).format(reason=rng.choice(VISIT_REASONS).lower())
        patients.append({
            # "SYN" prefix makes it obvious the identifier is synthetic.
            "ihi": f"SYN{i:09d}",
            "first_name": rng.choice(FIRST_NAMES[sex]),
            "last_name": rng.choice(LAST_NAMES),
            "date_of_birth": date(2026, 1, 1) - timedelta(days=age_days),
            "sex": sex,
            # 555 numbers are fictional, so no real phone number is generated.
            "phone": f"+353 555 {rng.randint(100000, 999999)}",
            "address_line": f"{rng.randint(1, 120)} {rng.choice(STREETS)}",
            "town": town,
            "county": county,
            "has_medical_card": rng.random() < 0.4,
            "clinical_notes": note[0].upper() + note[1:],
        })
    return patients


def generate_appointments(patient_ids: list[int], clinician_ids: list[int], start: date,
                          days: int = 14, seed: int = 2026) -> list[dict]:
    """Appointments in 15-minute slots on weekdays, 09:00 to 17:00."""
    rng = random.Random(seed)
    appointments = []
    for offset in range(days):
        day = start + timedelta(days=offset)
        if day.weekday() >= 5:
            continue
        for clinician_id in clinician_ids:
            for _ in range(rng.randint(4, 8)):
                slot = rng.randint(0, 31)  # 32 slots of 15 minutes from 09:00
                when = datetime.combine(day, time(9, 0)) + timedelta(minutes=15 * slot)
                appointments.append({
                    "patient_id": rng.choice(patient_ids),
                    "clinician_id": clinician_id,
                    "start_time": when,
                    "reason": rng.choice(VISIT_REASONS),
                    "status": "booked",
                })
    return appointments
