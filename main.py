from user import login
from mail_system import send_mail, receive_mail


def user_menu(current_user):
    while True:
        print("\n===== MAIN MENU =====")
        print("1. Send Mail")
        print("2. Receive Mail")
        print("3. Logout")

        choice = input("Enter your choice: ")

        if choice == "1":
            send_mail(current_user)

        elif choice == "2":
            receive_mail(current_user)

        elif choice == "3":
            print("Logging out...")
            break

        else:
            print("Invalid choice!")


def main():
    while True:
        print("\n===== LOGIN MENU =====")
        print("1. Login as User 1")
        print("2. Login as User 2")
        print("3. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            current_user = login("User 1")
            user_menu(current_user)

        elif choice == "2":
            current_user = login("User 2")
            user_menu(current_user)

        elif choice == "3":
            print("Exiting system...")
            break

        else:
            print("Invalid choice!")


if __name__ == "__main__":
    main()