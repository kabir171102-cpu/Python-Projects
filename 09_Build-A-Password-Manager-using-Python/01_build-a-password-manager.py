import pyperclip
import os

file_name = "passwords.txt"

def save_password():
    website = input("Enter the website: ").strip().lower()
    password = input("Enter the password: ")
    with open(file_name, "a") as f:
        f.write(f"{website} | {password}\n")

def get_password():
    website = input("Enter the website: ").strip().lower()

    with open(file_name, "r") as f:
        for line in f:
            saved_website, password = line.rstrip("\n").split(" | ", 1)

            if website == saved_website:
                print(line.strip())
                pyperclip.copy(password.strip())
                print("Password copied to clipboard!")
                break
        else:
            print("\nWebsite not found.")
            

def main():
    while True:
        print("\nPassword Manager.....")
        print("1. Save a password")
        print("2. Get a password")
        print("3. Exit")
        print()
        choice = input("Enter your choice: ")

        if choice == '1':
            print("Saving a password....")
            save_password()
            print("password saved.")
        elif choice == '2':
            print("Getting a password....")
            get_password()
        elif choice == '3':
            break
        else:
            print("Invalid choice. Please try again.")

main()