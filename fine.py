from datetime import datetime

def calculate_fine(issue_date_str, allowed_days):
    issue_date = datetime.strptime(issue_date_str, "%Y-%m-%d")
    today = datetime.now()

    total_days = (today - issue_date).days

    if total_days <= allowed_days:
        return total_days, 0   # no fine

    late_days = total_days - allowed_days

    fine = 0
    rate = 10

    for i in range(1, late_days + 1):
        fine += rate * i

    return total_days, fine