
import sys
from pathlib import Path
from datetime import date, timedelta

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from schedule_engine import calculate_forecast


# 20 different delayed vaccination scenarios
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
def test_delayed_vaccination(dob):

    birth_date = date.fromisoformat(dob)

    # Previous dose given on day 42
    previous_dose = birth_date + timedelta(days=42)

    # Recommended Dose 2 date is day 70
    due_date = birth_date + timedelta(days=70)

    # Patient visits 15 days after recommended date
    visit_date = due_date + timedelta(days=15)

    result = calculate_forecast(
        dob=dob,
        last_dose_date=previous_dose.isoformat(),
        dose_number=2,
        as_of_date=visit_date.isoformat()
    )

    assert result["next_dose"] == 2
    assert result["due_date"] == due_date.isoformat()
    assert result["status"] == "OVERDUE"
