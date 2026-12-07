
# Function to register a user
def registration():

    name = input("Enter your name: ")
    phone = input("Enter your phone number: ")
    email = input("Enter your email: ")

    # Save registration details
    with open("registration.txt", "a") as file:
        file.write(f"Name: {name}\n")
        file.write(f"Phone: {phone}\n")
        file.write(f"Email: {email}\n")
        file.write("-------------------------\n")

    print("Registration successful!")


# Function to count total registrations
def total_registration():

    count = 0

    try:
        with open("registration.txt", "r") as file:
            for line in file:
                if line.startswith("Name:"):
                    count += 1

        print("Total registrations:", count)

    except FileNotFoundError:
        print("Total registrations: 0")


# Function to display all registrations
def show_registration():

    try:
        with open("registration.txt", "r") as file:
            data = file.read()

            if data:
                print("\nAll Registered Users:")
                print(data)
            else:
                print("No registrations found.")

    except FileNotFoundError:
        print("No registrations found.")


# Main program
while True:

    print("\n===== REGISTRATION FORM =====")
    print("1. Register")
    print("2. Total Registrations")
    print("3. Show All Registrations")
    print("4. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        registration()

    elif choice == "2":
        total_registration()

    elif choice == "3":
        show_registration()

    elif choice == "4":
        print("Thank you!")
        break

    else:
        print("Invalid choice! Try again.")
