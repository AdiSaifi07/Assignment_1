def convertSecondsSinceMidnight(total_seconds):

    if not isinstance(total_seconds, int):
        return "Invalid input: seconds must be an integer."
    if total_seconds < 0 or total_seconds >= 24 *60 *60:
        return "Invalid input: seconds must be between 0 and 86399."

    hours_24 = total_seconds // 3600
    remaining_seconds = total_seconds % 3600
    minutes = remaining_seconds // 60
    seconds = remaining_seconds % 60

    if hours_24 < 12:
        period = "AM"
    else:
        period = "PM"

    hours_12 = hours_24 % 12
    if hours_12 == 0:
        hours_12 = 12

    return f"{hours_12}{minutes}{seconds}{period}"

print(convertSecondsSinceMidnight(16667))