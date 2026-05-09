pin = "2345"
balance = 20000.00

def Allow_cashout():
    print("1.Yes")
    print("2.No")
    print("0.Back")

    cashout = input("Allow Cashout: ")

    if cashout == '1':
        print("Cash out is Allowed")
    elif cashout == '2':
        print("Cash out is Not Allowed")
    elif cashout == '0':
        return
    else:
        print("Invalid option!")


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
        print("3.My Approvals")
        print("4.Report Fraud")
        print("5.Statements")
        print("0.Back")
        print("Change & '#' for next")

        choice = input("Enter an option: ")

        if choice == '1':
            my_Balance()

        elif choice == '2':
            Allow_cashout()

        elif choice == '0':
            break

        else:
            print("Invalid option!")


my_Wallet()