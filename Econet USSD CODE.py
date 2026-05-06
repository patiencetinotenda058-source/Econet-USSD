def ussd_menu():
    print("Dialing *143#...")
    print("Welcome to Econet Services")
    print("1. SMS")
    print("2. Bundles")
    print("3. Airtime")

    choice = input("Enter your choice: ")

    if choice == "1":
        sms_menu()
    elif choice == "2":
        bundle_menu()
    elif choice == "3":
        airtime_menu()
    else:
        print("Invalid option. Try again.")


def sms_menu():
    print("\n--- SMS Packages ---")
    print("1. 50 SMS - $1")
    print("2. 100 SMS - $2")

    option = input("Choose SMS package: ")

    if option == "1":
        print("You have successfully purchased 50 SMS.")
    elif option == "2":
        print("You have successfully purchased 100 SMS.")
    else:
        print("Invalid SMS option.")


def bundle_menu():
    print("\n--- Data Bundles ---")
    print("1. 100MB - $1")
    print("2. 1GB - $5")

    option = input("Choose bundle: ")

    if option == "1":
        print("You have successfully purchased 100MB.")
    elif option == "2":
        print("You have successfully purchased 1GB.")
    else:
        print("Invalid bundle option.")


def airtime_menu():
    print("\n--- Buy Airtime ---")
    amount = input("Enter amount to buy: $")

    try:
        amount = float(amount)
        print(f"You have successfully purchased ${amount} airtime.")
    except:
        print("Invalid amount entered.")


# Start USSD
ussd_menu()