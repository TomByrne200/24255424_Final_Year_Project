"""Tests for the synthetic data generator (no database needed)."""
from datetime import date

from app.synthetic import generate_appointments, generate_patients


def test_patients_are_repeatable():
    assert generate_patients(10) == generate_patients(10)


def test_identifiers_are_unique_and_marked_synthetic():
    patients = generate_patients(50)
    ihis = [p["ihi"] for p in patients]
    assert len(set(ihis)) == 50
    assert all(ihi.startswith("SYN") for ihi in ihis)


def test_appointments_only_on_weekdays():
    appointments = generate_appointments([1, 2, 3], [1], start=date(2026, 12, 7))
    assert appointments
    assert all(a["start_time"].weekday() < 5 for a in appointments)
