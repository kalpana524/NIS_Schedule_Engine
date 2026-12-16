
from datetime import date, timedelta


def calculate_pregnancy_td(
    first_antenatal_date,
    previous_td1_date=None,
    previous_pregnancy_two_doses=False,
    previous_two_doses_within_3_years=False
):
    today = date.fromisoformat(first_antenatal_date)

    # Check previous pregnancy vaccination history
    if (
        previous_pregnancy_two_doses
        and previous_two_doses_within_3_years
    ):
        return {
            "next_dose": "Td Booster",
            "recommended_date": today.isoformat()
        }

    # If no previous Td-1, recommend Td-1
    if previous_td1_date is None:
        return {
            "next_dose": "Td-1",
            "recommended_date": today.isoformat()
        }

    # Calculate Td-2 date
    td1_date = date.fromisoformat(previous_td1_date)

    td2_date = td1_date + timedelta(days=28)

    return {
        "next_dose": "Td-2",
        "recommended_date": td2_date.isoformat()
    }
