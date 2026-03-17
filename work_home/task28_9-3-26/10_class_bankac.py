#10. Create a class BankAccount with a constructor that initializes account holder name and balance. Display the account details.

class BankAccount:

    def __init__(self,holdername,balance):

        self.holdername=holdername
        self.balance=balance

    def display(self):

        print(self.holdername,self.balance)

BankAccount_instance=BankAccount("akshara",300000)

BankAccount_instance.display()
    