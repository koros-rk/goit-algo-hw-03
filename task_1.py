from datetime import datetime


def get_days_from_today(date: str):
    try:
        parsed_date = datetime.strptime(date, "%Y-%m-%d")
        today = datetime.today()

        return (today - parsed_date).days
    except ValueError:
        return None


if __name__ == "__main__":
    difference = get_days_from_today("2026-060-26")
    print(difference)
