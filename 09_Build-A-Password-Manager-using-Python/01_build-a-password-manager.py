
import pyperclip
import os

file_name = "passwords.txt"


def save_password():
    website = input("Enter the website: ").strip().lower()
    password = input("Enter the password: ")

    # Validate input
    if not website or not password.strip():
        print("Website and password cannot be empty.")
        return

    # Save password in file
    with open(file_name, "a") as f:
        f.write(f"{website} | {password}\n")

    print("Password saved successfully.")


def get_password():
    website = input("Enter the website: ").strip().lower()

    # Validate website
    if not website:
        print("Website cannot be empty.")
        return

    # Check whether file exists
    if not os.path.exists(file_name):
        print("No passwords saved yet.")
        return

    # Read passwords from file
    with open(file_name, "r") as f:
        for line in f:
            saved_website, password = line.rstrip("\n").split(" | ", 1)

            if website == saved_website:
                print(f"Website: {saved_website}")
                pyperclip.copy(password)
                print("Password copied to clipboard!")
                break
        else:
            print("Website not found.")


def main():
    while True:
        print("\nPassword Manager.....")
        print("1. Save a password")
        print("2. Get a password")
        print("3. Exit")

        choice = input("\nEnter your choice: ").strip()

        if choice == '1':
            print("\nSaving a password....")
            save_password()

        elif choice == '2':
            print("\nGetting a password....")
            get_password()

        elif choice == '3':
            print("Exiting Password Manager...")
            break

        else:
            print("Invalid choice. Please try again.")


if __name__ == "__main__":
    main()
