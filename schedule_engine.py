
import json
from datetime import date, timedelta


# Step 1: Load vaccine rules from JSON
def load_schedule():
    with open("nis_schedule.json", "r") as file:
        return json.load(file)


# Step 2: Calculate vaccine dates
def calculate_forecast(dob, last_dose_date, dose_number, as_of_date):
    schedule = load_schedule()

    vaccine = schedule["vaccines"][0]

    dose = next(
        d for d in vaccine["doses"]
        if d["dose_number"] == dose_number
    )

    dob = date.fromisoformat(dob)
    as_of_date = date.fromisoformat(as_of_date)

    recommended_date = dob + timedelta(
        days=dose["recommended_age_days"]
    )

    minimum_age_date = dob + timedelta(
        days=dose["minimum_age_days"]
    )

    interval_date = minimum_age_date

    if last_dose_date:
        last_date = date.fromisoformat(last_dose_date)
        interval_date = last_date + timedelta(
            days=dose["minimum_interval_days"]
        )

    earliest_date = max(minimum_age_date, interval_date)

    due_date = max(recommended_date, earliest_date)

    # Step 3: Determine vaccination status
    if as_of_date < earliest_date:
        status = "NOT YET ELIGIBLE"
    elif as_of_date < due_date:
        status = "UPCOMING"
    elif as_of_date == due_date:
        status = "DUE TODAY"
    else:
        status = "OVERDUE"

    return {
        "vaccine": vaccine["vaccine_name"],
        "next_dose": dose_number,
        "earliest_date": earliest_date.isoformat(),
        "due_date": due_date.isoformat(),
        "status": status
    }


# Step 4: Run an example
if __name__ == "__main__":

    result = calculate_forecast(
        dob="2026-01-01",
        last_dose_date="2026-02-12",
        dose_number=2,
        as_of_date="2026-03-12"
    )

    print("\n--- NIS VACCINE FORECAST ---")

    for key, value in result.items():
        print(f"{key}: {value}")
