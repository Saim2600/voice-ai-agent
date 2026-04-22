from datetime import datetime, timedelta
import re

def parse_date(date_str):
    if not date_str:
        return None
    if date_str.lower() == "tomorrow":
        return (datetime.now() + timedelta(days=1)).strftime("%Y-%m-%d")
    return date_str

def parse_time(time_str):
    if not time_str:
        return None
    if "am" in time_str.lower():
        return "10:00"
    return time_str