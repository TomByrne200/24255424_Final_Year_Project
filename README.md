# 24255424_Final_Year_Project
Repo for final year project
# Cybersecurity Assessment and Hardening of a Simulated Irish Healthcare Clinic

NCI BSc (Hons) in Computing (Cybersecurity) final year project.

Tom Byrne 

## Clinic roles
Role/Access (hardened version):

Receptionist/Patient details and appointments

Nurse/Read records, add nursing notes 

GP/Full clinical access 

IT Admin/Users, logs and backups. No clinical data 

## Tech stack
Frontend: React

Backend: Python, FastAPI

Database: PostgreSQL 16

Environment: Docker Compose

CI:GitHub Actions (backend tests run on every push)

## Repository structure

backend/ - FastAPI API

frontend/- React app

docs/  - project documentation and evidence

infra/ - infrastructure notes

docker-compose.yml - runs the database, backend and frontend together

.env.example  - template for local environment 
variables

.github/workflows/   - automated tests

## Running locally
Requires Docker Desktop.

Start the database, backend and frontend:

docker compose up --build

Open the app at http://localhost:5173.

The API runs at http://localhost:8000.