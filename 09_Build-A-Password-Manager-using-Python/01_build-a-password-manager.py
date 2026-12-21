
import pyperclip
import os

file_name = "passwords.txt"


def save_password():
    website = input("Enter the website: ").strip().lower()

    if not website:
        print("Website cannot be empty.")
        return

    # Check if website already exists
    if os.path.exists(file_name):
        with open(file_name, "r", encoding="utf-8") as f:
            for line in f:
                saved_website, separator, saved_password = (
                    line.rstrip("\n").partition(" | ")
                )

                if separator and website == saved_website:
                    print("Website already exists!")
                    return
    password = input("Enter the password: ")

    if not website or not password.strip():
        print("Website and password cannot be empty.")
        return

    # Read existing passwords
    passwords = {}

    if os.path.exists(file_name):
        print("Reading file:", os.path.abspath(file_name))
        with open(file_name, "r", encoding="utf-8") as f:
            for line in f:
                saved_website, separator, saved_password = (
                    line.rstrip("\n").partition(" | ")
                )

                if separator:
                    passwords[saved_website] = saved_password

    # Add or update password
    if website in passwords:
        print("Website already exists!")
        return
    passwords[website] = password

    # Save updated data
    with open(file_name, "w", encoding="utf-8") as f:
        for saved_website, saved_password in passwords.items():
            f.write(f"{saved_website} | {saved_password}\n")

    print("Password saved successfully.")


def get_password():
    website = input("Enter the website: ").strip().lower()

    if not website:
        print("Website cannot be empty.")
        return

    if not os.path.exists(file_name):
        print("No passwords saved yet.")
        return

    with open(file_name, "r", encoding="utf-8") as f:
        for line in f:
            saved_website, separator, password = (
                line.rstrip("\n").partition(" | ")
            )

            if separator and website == saved_website:
                print("Matched website:", repr(saved_website))
                print(f"Password: {password}")
                pyperclip.copy(password)
                print()
                print("Password copied to clipboard!")
                return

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
