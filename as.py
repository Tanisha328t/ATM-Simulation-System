import datetime

class ATM:
    def __init__(self):
        self.balance = 100000   # Initial balance
        self.pin = "1234"
        self.transactions = []

    # PIN Authentication
    def authenticate(self):
        for i in range(3):
            entered_pin = input("Enter PIN: ")
            if entered_pin == self.pin:
                print("Login Successful!\n")
                return True
            else:
                print(f"Wrong PIN! Attempts left: {2 - i}")
        print("Card Blocked!")
        return False

    # Log transactions with time
    def log(self, message):
        time = datetime.datetime.now().strftime("%d-%m-%Y %H:%M:%S")
        self.transactions.append(f"{time} - {message}")

    # Check Balance
    def check_balance(self):
        print(f"Current Balance: ₹{self.balance}")
        self.log("Checked Balance")

    # Deposit Money
    def deposit(self):
        try:
            amount = float(input("Enter amount to deposit: ₹"))
            if amount > 0:
                self.balance += amount
                print(f"₹{amount} deposited successfully!")
                print(f"Updated Balance: ₹{self.balance}")
                self.log(f"Deposited ₹{amount}")
            else:
                print("Invalid amount!")
        except:
            print("Enter a valid number!")

    # Withdraw Money
    def withdraw(self):
        try:
            amount = float(input("Enter amount to withdraw: ₹"))
            if amount <= 0:
                print("Invalid amount!")
            elif amount > self.balance:
                print("Insufficient Balance!")
            else:
                self.balance -= amount
                print(f"₹{amount} withdrawn successfully!")
                print(f"Remaining Balance: ₹{self.balance}")
                self.log(f"Withdrawn ₹{amount}")
        except:
            print("Enter a valid number!")

    # Change PIN
    def change_pin(self):
        old_pin = input("Enter current PIN: ")
        if old_pin == self.pin:
            new_pin = input("Enter new PIN (4 digits): ")
            confirm_pin = input("Confirm new PIN: ")
            if new_pin == confirm_pin and new_pin.isdigit() and len(new_pin) == 4:
                self.pin = new_pin
                print("PIN changed successfully!")
                self.log("PIN Changed")
            else:
                print("Invalid PIN format or mismatch!")
        else:
            print("Wrong current PIN!")

    # Transaction History
    def show_transactions(self):
        if not self.transactions:
            print("No transactions yet.")
        else:
            print("\n--- Transaction History ---")
            for t in self.transactions:
                print(t)

# Main Program
atm = ATM()

if atm.authenticate():
    while True:
        print("\n===== ATM MENU =====")
        print("1. Check Balance")
        print("2. Deposit Money")
        print("3. Withdraw Money")
        print("4. Change PIN")
        print("5. Transaction History")
        print("6. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            atm.check_balance()
        elif choice == "2":
            atm.deposit()
        elif choice == "3":
            atm.withdraw()
        elif choice == "4":
            atm.change_pin()
        elif choice == "5":
            atm.show_transactions()
        elif choice == "6":
            print("Thank you for using ATM!")
            break
        else:
            print("Invalid choice!")