
import sys
from pathlib import Path
from datetime import date, timedelta

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from schedule_engine import calculate_forecast


# 20 different patient date scenarios
PATIENT_DOBS = [
    "2024-01-01", "2024-02-10", "2024-03-15",
    "2024-04-20", "2024-05-12", "2024-06-18",
    "2024-07-22", "2024-08-05", "2024-09-14",
    "2024-10-25", "2024-11-11", "2024-12-19",
    "2025-01-08", "2025-02-16", "2025-03-21",
    "2025-04-13", "2025-05-17", "2025-06-24",
    "2025-07-09", "2025-08-28"
]


@pytest.mark.parametrize("dob", PATIENT_DOBS)
def test_on_time_vaccination(dob):

    birth_date = date.fromisoformat(dob)

    # Illustrative Dose 1 date
    previous_dose = birth_date + timedelta(days=42)

    # Illustrative recommended date for Dose 2
    due_date = birth_date + timedelta(days=70)

    result = calculate_forecast(
        dob=dob,
        last_dose_date=previous_dose.isoformat(),
        dose_number=2,
        as_of_date=due_date.isoformat()
    )

    assert result["next_dose"] == 2
    assert result["earliest_date"] == due_date.isoformat()
    assert result["due_date"] == due_date.isoformat()
    assert result["status"] == "DUE TODAY"
