import logging


logging.basicConfig(
    filename="employee_login.log",
    level=logging.INFO,
    format="%(levelname)s: %(message)s"
)

class InvalidLoginError(Exception):
    pass

emp_username="Employee"
emp_password="1234"
max_attempts=3

def employee_login():
    attempts=0
    while attempts < max_attempts:
        try:
            username=input("enter username:")
            password=input("enter password:")

            if username == "" or password == "":
                raise ValueError("fields cannot be empty")

            if username != emp_username or password != emp_password:
                raise InvalidLoginError("invalid username or password")

        except ValueError as e:
            print("error:", e)
            logging.warning("empty login field")
            attempts += 1

        except InvalidLoginError as e:
            print("login failed", e)
            logging.warning("failed login attempt")
            attempts += 1

        else:
            print("login successful")
            logging.info("login successful")
            break
        finally:
            print("login completed")

    if attempts == max_attempts:
        print("maximum limit reached")
        logging.error("maximum login attempts exceeded")

employee_login()        

