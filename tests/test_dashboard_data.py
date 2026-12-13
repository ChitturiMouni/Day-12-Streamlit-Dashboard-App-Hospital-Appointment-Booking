from pathlib import Path
import pandas as pd

DATA = Path(__file__).parents[1] / "data" / "appointments.csv"

def test_dataset_has_required_columns():
    df = pd.read_csv(DATA)
    assert {"appointment_id", "appointment_date", "department", "status", "booking_channel", "appointment_fee"} <= set(df.columns)

def test_dataset_is_not_empty_and_fees_nonnegative():
    df = pd.read_csv(DATA)
    assert len(df) > 0
    assert (df["appointment_fee"] >= 0).all()

def test_appointment_ids_are_unique():
    df = pd.read_csv(DATA)
    assert df["appointment_id"].is_unique
