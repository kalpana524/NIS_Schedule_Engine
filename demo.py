
from schedule_engine import calculate_forecast
from pregnancy_rules import calculate_pregnancy_td


def show_child_forecast():
    print("\n===== CHILD VACCINATION FORECAST =====")

    result = calculate_forecast(
        dob="2026-01-01",
        last_dose_date="2026-02-12",
        dose_number=2,
        as_of_date="2026-03-20"
    )

    for key, value in result.items():
        print(f"{key}: {value}")


def show_pregnancy_forecast():
    print("\n===== PREGNANCY VACCINATION FORECAST =====")

    result = calculate_pregnancy_td(
        first_antenatal_date="2026-12-15",
        previous_td1_date="2026-12-01"
    )

    for key, value in result.items():
        print(f"{key}: {value}")


if __name__ == "__main__":
    show_child_forecast()
    show_pregnancy_forecast()
