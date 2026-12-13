# Day 12 – Streamlit Dashboard App: Hospital Appointment Booking

An interactive Streamlit dashboard for exploring synthetic historical hospital appointment and billing records.

## Features
- Date, department, and appointment-status filters
- KPI metrics: appointments, completed appointments, illustrative revenue, completion rate
- Monthly appointment and revenue charts
- Department and booking-channel analysis
- Filtered table and CSV export
- Input validation, automated tests, GitHub Actions CI, and external configuration

## Quick start (Windows PowerShell)
```powershell
py -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
streamlit run app.py
```

## Checks
```powershell
python -m pytest -v
```

## Data and interpretation
`data/appointments.csv` is synthetic. Revenue is calculated as the sum of fees for records marked `Completed`; it is an illustrative proxy and does not account for refunds, discounts, insurance adjustments, or actual payment settlement.

## Security notes
No credentials are required or stored. The app reads a project-local CSV and JSON configuration. Do not upload real patient-identifiable information to this demo. Apply authentication, authorization, encrypted storage, audit logging, and privacy review before production use.
