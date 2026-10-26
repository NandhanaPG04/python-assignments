logged_in = False


def login():
    global logged_in

    username=input("enter the username: ")
    password=input("enter the password: ")

    if username == "quest" and password == "quest123":
        logged_in = True
        print("login successful")
    else:
        print("invalid username or password")

def login_required(func):
    def wrapper():
        if logged_in:
            func()
        else:
            print("Access denied")
    return wrapper

@login_required
def home():
    print("welcome to home page")

def about():
    print("welcome to our About page")
    print("this is our user portal")

@login_required
def profile():
    print("welcome to our profile")

def main():
    while True:
        print("\n======USER PORTAL======")
        print("1.Login")
        print("2.Home")
        print("3.About")
        print("4.Profile")
        print("5.Exit")

        choice=input("enter your choice  ")

        if choice == "1":
            login()
        elif choice == "2":
            home()
        elif choice == "3":
            about()
        elif choice == "4":
            profile()
        elif choice == "5":
            print("Exiting program....")
            break
        else:
            print("invalid choice!,Try again")

            
main()


