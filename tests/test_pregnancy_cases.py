
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from pregnancy_rules import calculate_pregnancy_td


# 20 pregnancy vaccination scenarios
PREGNANCY_DATES = [
    "2026-01-01", "2026-01-05", "2026-01-10",
    "2026-01-15", "2026-01-20", "2026-01-25",
    "2026-02-01", "2026-02-05", "2026-02-10",
    "2026-02-15", "2026-02-20", "2026-02-25",
    "2026-03-01", "2026-03-05", "2026-03-10",
    "2026-03-15", "2026-03-20", "2026-03-25",
    "2026-04-01", "2026-04-05"
]


@pytest.mark.parametrize("visit_date", PREGNANCY_DATES)
def test_pregnancy_td1_cases(visit_date):

    result = calculate_pregnancy_td(
        first_antenatal_date=visit_date
    )

    assert result["next_dose"] == "Td-1"
    assert result["recommended_date"] == visit_date


@pytest.mark.parametrize("visit_date", PREGNANCY_DATES)
def test_pregnancy_td2_cases(visit_date):

    result = calculate_pregnancy_td(
        first_antenatal_date=visit_date,
        previous_td1_date=visit_date
    )

    assert result["next_dose"] == "Td-2"


@pytest.mark.parametrize("visit_date", PREGNANCY_DATES)
def test_pregnancy_td_booster_cases(visit_date):

    result = calculate_pregnancy_td(
        first_antenatal_date=visit_date,
        previous_pregnancy_two_doses=True,
        previous_two_doses_within_3_years=True
    )

    assert result["next_dose"] == "Td Booster"
    assert result["recommended_date"] == visit_date
