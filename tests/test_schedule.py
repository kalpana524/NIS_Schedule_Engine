
import sys
from pathlib import Path

# Allow Python to find schedule_engine.py
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from schedule_engine import calculate_forecast


def test_dose_is_due_today():
    result = calculate_forecast(
        dob="2026-01-01",
        last_dose_date="2026-02-12",
        dose_number=2,
        as_of_date="2026-03-12"
    )

    assert result["next_dose"] == 2
    assert result["earliest_date"] == "2026-03-12"
    assert result["status"] == "DUE TODAY"


def test_dose_is_not_yet_eligible():
    result = calculate_forecast(
        dob="2026-01-01",
        last_dose_date="2026-02-12",
        dose_number=2,
        as_of_date="2026-03-01"
    )

    assert result["status"] == "NOT YET ELIGIBLE"


def test_dose_is_overdue():
    result = calculate_forecast(
        dob="2026-01-01",
        last_dose_date="2026-02-12",
        dose_number=2,
        as_of_date="2026-03-20"
    )

    assert result["status"] == "OVERDUE"

def test_minimum_interval_delays_eligibility():
    result = calculate_forecast(
        dob="2026-01-01",
        last_dose_date="2026-02-20",
        dose_number=2,
        as_of_date="2026-03-15"
    )

    assert result["earliest_date"] == "2026-03-20"
    assert result["status"] == "NOT YET ELIGIBLE"

def test_delayed_dose_catch_up():
    result = calculate_forecast(
        dob="2026-01-01",
        last_dose_date="2026-02-12",
        dose_number=2,
        as_of_date="2026-04-01"
    )

    assert result["next_dose"] == 2
    assert result["earliest_date"] == "2026-03-12"
    assert result["status"] == "OVERDUE"

from pregnancy_rules import calculate_pregnancy_td


def test_pregnancy_td1():
    result = calculate_pregnancy_td(
        first_antenatal_date="2026-12-15"
    )

    assert result["next_dose"] == "Td-1"
    assert result["recommended_date"] == "2026-12-15"


def test_pregnancy_td2():
    result = calculate_pregnancy_td(
        first_antenatal_date="2026-12-15",
        previous_td1_date="2026-12-01"
    )

    assert result["next_dose"] == "Td-2"
    assert result["recommended_date"] == "2026-12-29"


def test_pregnancy_td_booster():
    result = calculate_pregnancy_td(
        first_antenatal_date="2026-12-15",
        previous_pregnancy_two_doses=True,
        previous_two_doses_within_3_years=True
    )

    assert result["next_dose"] == "Td Booster"
