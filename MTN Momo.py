users = {
    "0200052134": "Eugene",
    "0595837513": "Barison",
    "0246166476": "Kwadwo"
}

pin = "2345"
balance = 2000.00


def next_page():
    print("Services")
    print("6)My Wallet")
    print("7)Just4U(Offers for you)")
    print("8)Momo App(300MB free data)")
    choice = input("Select an option: ")

    if choice == '6':
        my_Wallet()


def Choice():
    choice = input("Select an option: ")
    return choice


def Receiver_num():
    global balance

    number = input("Enter phone Number: ")
    number_again = input("Confirm Phone number: ")

    if not number.isdigit():
        print("Should contain only numbers")
        return

    elif len(number) != 10:
        print("Invalid phone Number")
        return

    elif number != number_again:
        print("Phone numbers do not match")
        return

    else:
        print("Valid")

    if number in users:
        amount = float(input("Enter amount: "))

        if amount > balance:
            print("Insufficient balance")

        else:
            print(f"Transfer to {users[number]} for GHS {amount:.2f} with Reference:1. Fee is GHS 0.00, Tax amount is GHS 0.00. Total Amount is GHS {amount:.2f}.")

            entered_pin = input("Enter MM PIN or 2 to cancel: ")

            if entered_pin == pin:
                balance -= amount
                print(f"Transfer successful. New balance is GHS {balance:.2f}")

            elif entered_pin == '2':
                print("Transaction cancelled")

            else:
                print("Invalid Pin!")

    else:
        print("User not found")


def Transfer_Money():
    while True:
        print("More offers await on the new MomMo App\n")
        print("1)MoMo User")
        print("2)Non MoMo User")
        print("3)Send with Care")
        print("4)Favorite")
        print("5)Other Networks")
        print("6)Bank Account")
        print("# for next")

        choice = input("Enter an option: ")

        if choice == '1':
            Receiver_num()

        elif choice == '2':
            Receiver_num()

        elif choice == '3':
            Receiver_num()

        elif choice == '4':
            pass

        elif choice == '5':
            print("1)AT")
            print("2)Telecel")
            print("3)E-Switch")
            print("4)G- Money")
            print("5)Zee-Pay")
            print("0) back")

            choose = input("select an option: \n")

            if choose == '1':
                Receiver_num()

            elif choose == '2':
                Receiver_num()

            elif choose == '3':
                pass

            elif choose == '4':
                pass

            elif choose == '0':
                Transfer_Money()

        elif choice == '#':
            next_page()

        break


def MomoPay_Bills():
    pass
    


def Airtime_Bundles():
    pass


def Financial():
    pass

def Allow_cashout():
    print("1.Yes")
    print("2.No")
    print("0.Back")
    cashout = input("Allow Cashout: ")
    if cashout == '1':
        print("Cash out is Allowed")
    else:
        print("Failed!")
    
def my_Balance():
    entered_pin = input("Fee is GHS 0.00. Enter MM PIN: ")

    if entered_pin == pin:
        print(f"Current Balance: GHS {balance:.2f}, Available Balance: GHS {balance:.2f}")

    else:
        print("Invalid Pin!")


def my_Wallet():
    while True:
        print("\n1.Check Balance")
        print("2.Allow Cash Out")
        print("3)My Approvals")
        print("4)Report Fraud")
        print("5)Statements")
        print("Change & '#' for next")

        choice = input("Enter an option: ")

        if choice == '1':
            my_Balance()
        
        if choice == '2':
            Allow_cashout()

        break


print("Unlock more deals, try our new MoMo App\n")
print("1) Transfer Money")
print("2)MoMoPay&Pay Bill")
print("3) Airtime&Bundles")
print("4) Allow Cash Out")
print("5) Financial")
print("# for next")

choice = input("Select an Option: ")

if choice == '1':
    Transfer_Money()

elif choice == '2':
    MomoPay_Bills()

elif choice == '3':
    Airtime_Bundles()

elif choice == '4':
    Allow_cashout()

elif choice == '5':
    Financial()
    

elif choice == '#':
    next_page()
    

