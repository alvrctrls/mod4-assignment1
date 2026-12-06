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
    if 1945 <= year <= current_year:        # checks if too old or young
        return True
    else:
        return False

def authenticate_user(users_db):
    while True:
        email = input("Enter your email: ").strip()
        if not is_valid_email(email):
            print("Invalid email format. Please try again.")
            log_error(f"Invalid email format: {email}")
            continue

        password = input("Enter password: ").strip()
        if password == "":
            print("Password can't be empty.\n")
            log_error(f"Empty password entered for email: {email}")
            continue
        if email in users_db and users_db[email] == password:
            print("Login successful!\n")
            return True                                                         
        else:
            print("Incorrect email or password. Please try again.\n")
            log_error(f"Authentication failed for email: '{email}'")

def calculate_age(birth_year, current_year):
    return current_year - birth_year

def main():
    users_db = {
        "alvar@moringa.com": "alvar123",
        "johndoe@moringa.com": "john123",
    } 

    current_year = datetime.now().year
    print(f"Welcome {current_year}!\n")  

    
    try:
        if authenticate_user(users_db):
            while True:  
                boy_input = input("Enter your year of birth: ").strip()
                if is_valid_year(boy_input, current_year):
                    birth_year = int(boy_input)
                    break
                else:
                    print("Invalid year, too old or too young.")
                    log_error(f"Invalid year entered: {boy_input}")

            age = calculate_age(birth_year, current_year)
            print(f"You are {age} years old.")
    except Exception as e:
        print("An error occurred.")
        log_error(f"Error: {e}")

main()