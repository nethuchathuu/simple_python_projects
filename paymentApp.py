class User:

    # initialize user with name 

    def __init__(self, name, balance=0):

        self.name = name

        self.balance = balance

    #show user balance    

    def show_balance(self):
        print(f"{self.name}, your balance is Rs.{self.balance}")

    #add money to balance

    def add_money(self, amount):
        self.balance += amount

        print(f"Rs.{amount} added. Nw balance is Rs.{self.balance}")

    #send money to another user

    def send_money(self, receiver, amount):
        if self.balance >= amount:
            self.balance -=amount
            receiver.balance += amount

            print(f"sent Rs.{amount} to {receiver.name}")

        else:
            print("Insufficient balance")

    #show menu and handle choice

def main():
    user1 = User("Nethmi", 100)

    user2 = User("Gihan", 50)

    while True:
        print("\n--- Payment App ---")

        print("1. Show Balance")
        print("2. Add Money")
        print("3. Send Money")
        print("4. Exit")
    
        choice = int(input("Enter Your Choice: "))

        if choice == 1:
            user1.show_balance()
        elif choice == 2:
            amount = float(input("Enter amount to add: "))
            user1.add_money(amount)
        elif choice == 3:
            amount = float(input("Enter amount to send: "))
            user1.send_money(user2, amount)
        elif choice == 4:
            print("Exiting the app...")
            break
        else:
            print("Invalid Choice!")


#run the app

if __name__ == "__main__":
    main()
