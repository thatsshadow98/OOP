


# Encapsulation: A capsule hides whats inside it and only exposes what people need to use
# Real life examples:

# 1. Bank Account
# - It has properties like owner name, balance
# - But you cannot directly access the balance   (you have to make function for checking balance)
# - The balance property is encapsulated


class BankAccount:

    #initialize the properties
    def __init__(self, owner_name, balance):
        self.owner_name = owner_name  # public property
        self.__balance =  balance  # private property (encapsulated)


    def deposit(self, deposit_account):
            self.__balance =  self.__balance +  deposit_amount
            print("You have deposited", deposit_account)
        
    def withdraw(self, withdraw_amount):
            self.__balance = self.__balance - withdraw_amaount
            print("You have withdrawn", withdrawn_amount)
        
    def  check_balance(self):
        print("Your balance is", self.__balance)


account1 = BankAccount("Lewis Hamilton", 90000)
account2 = BankAccount("Max Verstaphen", 100000)
account3 = BankAccount("Kimi Antoneli", 79000)


# show the proeperties
print(account1.owner_name)

# print(account1._balance)  --  cannot access


account1.check_balance()

account2.check_balance()