import json
import random
import string
from pathlib import Path

class Bank:
  database = 'data.json'
  data = []

  try:
    if Path(database).exists():
      with open(database) as fs:
        data = json.loads(fs.read())
    else:
      print("No such file exists")
  except Exception as err:
    print(f"An exception occurred as {err}")


  @classmethod
  def __updateDetails(cls):
    with open(cls.database, "w") as fs:
      fs.write(json.dumps(Bank.data))

  @classmethod
  def __accountGenerate(cls):
    alpha = random.choices(string.ascii_letters, k=3)
    num = random.choices(string.digits, k=3)
    spchar = random.choices("!@#$%^&*", k=2)
    id = alpha + num + spchar
    random.shuffle(id)
    return "".join(id)

  def createAccount(self):    
    information = {
      "name": input("Enter your name: "),
      "age": int(input("Enter your age: ")),
      "email": input("Enter your email: "),
      "pin": int(input("Enter a 4 digit pin you want to create: ")),
      "accountNumber": Bank.__accountGenerate(),
      "balance": 0
    }

    if(information['age'] < 18 or len(str(information['pin'])) != 4):
      print("Sorry, you cannot create an account. You must be 18 or older and the pin must be exactly 4 digits")
    else:
      print("Your account was created successfully")
      for i in information:
        print(f"{i}: {information[i]}")
      print("Please note down your account details")

      Bank.data.append(information)
      Bank.__updateDetails()

  def depositMoney(self):
    accountNumber = input("Please enter your account number: ")
    pin = int(input("Please enter your pin: "))

    userData = [ i for i in self.data if i["accountNumber"] == accountNumber and i["pin"] == pin ]
    if not userData:
      print("Account number or pin is incorrect")
    else:
      amount = int(input("Enter the amount you want to deposit: "))
      if amount > 10000 or amount <= 0:
        print("Sorry, you can only deposit an amount above 0 and below 10000")
      else:
        userData[0]["balance"] += amount
        Bank.__updateDetails()
        print(f"Amount deposited successfully. Your balance is now {userData[0]["balance"]}")

  def withdrawMoney(self):
    accountNumber = input("Please enter your account number: ")
    pin = int(input("Please enter your pin: "))

    userData = [i for i in self.data if i["accountNumber"] == accountNumber and i["pin"] == pin]
    if not userData:
      print("Account number or pin is incorrect")
    else:
      amount = int(input("Enter the amount you want to withdraw: "))
      if amount < 0 and amount > amount > userData[0]["balance"]:
        print("Sorry, you can't withdraw that much amount")
      else:
        userData[0]["balance"] -= amount
        Bank.__updateDetails()
        print("Money withdrawn successfully")

  def viewDetails(self):
    accountNumber = input("Please enter your account number: ")
    pin = int(input("Please enter your pin: "))

    userData = [i for i in self.data if i["accountNumber"] == accountNumber and i["pin"] == pin]
    if not userData:
      print("Account number or pin is incorrect")
    else:
      userDetails = userData[0]
      print("Here are your account details:")
      for i in userDetails:
        if i != "pin":
          print(f"{i}: {userDetails[i]}")

  def updateDetails(self):
    accountNumber = input("Please enter your account number: ")
    pin = int(input("Please enter your pin: "))

    userData = [i for i in self.data if i["accountNumber"] == accountNumber and i["pin"] == pin]
    if not userData:
      print("Account number or pin is incorrect")
    else:
      userDetails = userData[0]

      name = input("Enter new name or press enter to skip: ")
      if name.strip() != "":
        userDetails["name"] = name

      email = input("Enter new email or press enter to skip: ")
      if email.strip() != "":
        userDetails["email"] = email

      newPin = input("Enter new 4 digit pin or press enter to skip: ")
      if newPin.strip() != "":
        userDetails["pin"] = int(newPin)

      Bank.__updateDetails()
      print("Details updated successfully")

  def deleteAccount(self):
    accountNumber = input("Please enter your account number: ")
    pin = int(input("Please enter your pin: "))

    userData = [i for i in self.data if i["accountNumber"] == accountNumber and i["pin"] == pin]
    if not userData:
      print("Account number or pin is incorrect")
    else:
      confirm = input("Are you sure you want to delete this account? (y/n): ")
      if confirm.strip().lower() == "y":
        Bank.data.remove(userData[0])
        Bank.__updateDetails()
        print("Account deleted successfully")
      else:
        print("Account deletion cancelled")

user = Bank()

print("Press 1 for Creating an account")
print("Press 2 for Deposit the money")
print("Press 3 for Withdrawing the money")
print("Press 4 for View Bank details")
print("Press 5 for Update Bank details")
print("Press 6 for Delete the Bank account")

check = int(input("Please select an option: "))

if check == 1:
  user.createAccount()
elif check == 2:
  user.depositMoney()
elif check == 3:
  user.withdrawMoney()
elif check == 4:
  user.viewDetails()
elif check == 5:
  user.updateDetails()
elif check == 6:
  user.deleteAccount()
else:
  print("Invalid option")