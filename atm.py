balance = 10000

print("------------ATM MACHINE-----------")
pin = int(input("Enter your pin number: "))

if pin == 6756:
    print("---LOGIN SUCCESSFUL---\n")

    print("1. Check Balance")
    print("2. Withdraw Balance")
    print("3. Deposit Balance")
    print("4. Exit")
    print("-----------------------")

    option = int(input("Choose Option: "))

    if option == 1:
        print(f"Your Balance: {balance:.2f}")

    elif option == 2:
        amount = float(input("Withdraw amount: "))

        if amount > 0 and amount <= balance:
            balance -= amount
            print("Withdraw Successful")
            print(f"Your Remaining Balance: {balance:.2f}")
        else:
            print("Invalid or Insufficient Balance")

    elif option == 3:
        amount = float(input("Deposit amount: "))

        if amount > 0:
            balance += amount
            print("Deposit Successful")
            print(f"Now your Total Balance: {balance:.2f}")
        else:
            print("Invalid Deposit Amount")

    elif option == 4:
        print("Thank you for using our ATM service.")

    else:
        print("Invalid Option")

else:
    print("Wrong PIN")
