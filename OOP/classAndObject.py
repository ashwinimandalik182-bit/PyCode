class BankAcc:
    amount=None
    def __init__(self,acc_no,owner_no,owner_name,balance):
        self.acc_no=acc_no
        self.owner_no=owner_no
        self.owner_name=owner_name
        self.balance=balance
    def deposit(self,amount):
        self.balance=self.balance+amount
        print("Amount Deposit Successfully")
    def withdraw(self,amount):
        if amount<=self.balance:
             self.balance=self.balance-amount
             print("balance withdraw Successfully")
        else:
             print("Insufficient balance")
    def check_bal(self):
        print("Current Balance:",self.balance)
b1=BankAcc(1,23,"Ashwini",20000)
b1.deposit(1000)
# b1.check_bal()
b1.withdraw(200)
b1.check_bal()