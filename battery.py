import re

BATTERY_REGEX = re.compile(r"(?:bateria|battery|kondycja)?\s*(\d{2,3})\s*%", re.I)

def extract_battery(text: str):
    match = BATTERY_REGEX.search(text)
    if not match:
        return None
    value = int(match.group(1))
    if 0 < value <= 100:
        return value
    return None