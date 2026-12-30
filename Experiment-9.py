import os

class Bank:

    def __init__(self):
        self.accounts={}

    def createAccount(self):

        acc=input("Account Number : ")

        if acc in self.accounts:
            print("Account Already Exists")
            return

        name=input("Customer Name : ")
        pin=input("Create 4 Digit PIN : ")

        balance=float(input("Initial Deposit : "))

        self.accounts[acc]={
          "Name":name,
            "PIN":pin,
            "Balance":balance
        }

        print("Account Created Successfully")

    def deposit(self):

        acc=input("Account Number : ")

        if acc not in self.accounts:
            print("Invalid Account")
            return

        amount=float(input("Deposit Amount : "))

        self.accounts[acc]["Balance"]+=amount

        print("Amount Deposited Successfully")

    def withdraw(self):

        acc=input("Account Number : ")

        if acc not in self.accounts:
            print("Invalid Account")
            return

        pin=input("Enter PIN : ")

        if pin!=self.accounts[acc]["PIN"]:
            print("Incorrect PIN")
            return

        amount=float(input("Withdraw Amount : "))

        if amount<=self.accounts[acc]["Balance"]:

            self.accounts[acc]["Balance"]-=amount

            print("Transaction Successful")

        else:
          def balance(self):

        acc=input("Account Number : ")

        if acc not in self.accounts:

            print("Invalid Account")

            return

        pin=input("PIN : ")

        if pin==self.accounts[acc]["PIN"]:

            print("Balance =",self.accounts[acc]["Balance"])

        else:

            print("Invalid PIN")

    def display(self):

        print("\nCUSTOMER DETAILS\n")

        for acc,data in self.accounts.items():

            print("--------------------------------")

            print("Account :",acc)

            print("Name :",data["Name"])

            print("Balance :",data["Balance"])

            print("--------------------------------")

    def save(self):

        file=open("accounts.txt","w")

        for acc,data in self.accounts.items():

            file.write(f"{acc},{data['Name']},{data['PIN']},{data['Balance']}\n")

        file.close()
       def load(self):

        if not os.path.exists("accounts.txt"):
            return

        file=open("accounts.txt","r")

        for line in file:

            acc,name,pin,balance=line.strip().split(",")

            self.accounts[acc]={
                "Name":name,
                "PIN":pin,
                "Balance":float(balance)
            }

        file.close()


bank=Bank()

bank.load()

while True:

    print("\nBANK MANAGEMENT SYSTEM")

    print("1.Create Account")

    print("2.Deposit")

    print("3.Withdraw")

    print("4.Check Balance")

    print("5.Display All Accounts")

    print("6.Save Records")

    print("7.Exit")

    choice=int(input("Enter Choice : "))

    try:

        if choice==1:

            bank.createAccount()

        elif choice==2:

            bank.deposit()

        elif choice==3:

            bank.withdraw()

        elif choice==4:

            bank.balance()

        elif choice==5:

            bank.display()

        elif choice==6:

            bank.save()

            print("Records Saved Successfully")

        elif choice==7:

            bank.save()

            print("Thank You")

            break

        else:

            print("Invalid Choice")

    except Exception as e:

        print("Error :",e)




            print("Insufficient Balance")
