from file_handler import read_file, save_file

USER_FILE = "users.txt"


class User:
    def __init__(self, name, mobile, email=""):
        self.name = name
        self.mobile = mobile
        self.email = email

    def to_record(self):
        return [self.name, self.mobile, self.email]


def create_profile():
    print("\nCREATE USER PROFILE")
    name = input("Enter your name: ").strip()
    mobile = input("Enter your 10-digit mobile number: ").strip()
    email = input("Enter email (optional): ").strip()

    if name == "":
        print("Name cannot be empty.")
        return None

    if not mobile.isdigit() or len(mobile) != 10:
        print("Enter a valid 10-digit mobile number.")
        return None

    users = read_file(USER_FILE)
    for record in users:
        if len(record) >= 2 and record[1] == mobile:
            print("This mobile number is already registered.")
            return None

    user = User(name, mobile, email)
    save_file(USER_FILE, user.to_record())
    print("Profile created successfully.")
    return user.to_record()


def view_profile(user):
    print("\nUSER PROFILE")
    print("Name:", user[0])
    print("Mobile:", user[1])
    print("Email:", user[2] if len(user) > 2 else "")


def login():
    mobile = input("Enter your registered mobile number: ").strip()
    for record in read_file(USER_FILE):
        if len(record) >= 2 and record[1] == mobile:
            print("Login successful.")
            return record

    print("User not found.")
    return None


def start_application():
    while True:
        users = read_file(USER_FILE)

        if not users:
            print("\nNo profile found. Please create a profile.")
            user = create_profile()
            if user is not None:
                return user
            continue

        print("\n1. Login")
        print("2. Create New User")
        print("3. Exit")
        choice = input("Enter your choice: ").strip()

        if choice == "1":
            user = login()
            if user is not None:
                return user
        elif choice == "2":
            user = create_profile()
            if user is not None:
                return user
        elif choice == "3":
            return None
        else:
            print("Invalid choice.")
