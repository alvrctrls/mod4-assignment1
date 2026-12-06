import re
from datetime import datetime

def log_error(error_message):
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    file = open("error_log.txt", "a")
    file.write(f"[{timestamp}] ERROR: {error_message}\n")
    file.close()

def is_valid_email(email):
    pattern = r"^[\w\.-]+@[\w\.-]+\.\w+$"
    if re.match(pattern, email):
        return True
    else:
        return False

def is_valid_year(year_text, current_year):
    if not year_text.isdigit():
        return False
    year = int(year_text)
    if 1900 <= year <= current_year:        #too old or young
        return True
    else:
        return False
