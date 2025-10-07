from copy import Error
import getpass

import os 

def clr_screen():
    try:
        os.system('cls')
    except:
        os.system('clear')

def wait(seconds):
  import time
  print("Loading", end='')
  for i in range(1, seconds+1):
    time.sleep(1)
    print(". ", end='')
  print()

# session User
active_user = None 


# -------------------Models---------------------------------------- #
class User:
  """
  User entity model.
  """
  users = []
  count = 0

  def __init__(self, username, pwd):
    User.count += 1
    self.id = User.count # pk, int
    self.username = username # varchar
    self.__password = pwd # varbinary/varchar
    User.users.append(self)
  
  @property
  def getPassword(self):
    return self.__password

  def setPassword(self, newPwd):
    self.__password = newPwd

  def __str__(self):
    return f"User: {self.username.capitalize()}."

  
class Account:
  """
  Account Entity modelling.
  """
  accounts = []
  count = 0

  def __init__(self, user):
    Account.count += 1
    self.account_number = Account.count # pk, int
    self.account_holder = user # foreign key, user object
    self.__balance = 0
    Account.accounts.append(self)

  def display(self):
    """
    Display account details.
    This can be used to show info to users in console.
    """
    info = f"""
    Account No.\t:\t{self.account_number}
    Account Holder:\t{self.account_holder.username.capitalize()}
    Balance\t:\t{self.__balance}
    """
    print(info)

  @classmethod 
  def fetchAccounts(cls, user):
    """Retrieves list of accounts associated with user."""
    accounts = []
    for account in cls.accounts:
      if account.account_holder == user:
        accounts.append(account)
    return accounts

  @classmethod
  def getAccountById(cls, account_id):
    for account in cls.accounts:
      if account.account_number == account_id:
        return account


  @property
  def getBalance(self):
    return self.__balance

  def deposit(self, amount):
    self.__balance += amount

  def withdraw(self, amount):
    if amount > self.__balance:
      raise ValueError("Balance not sufficient.")
    else:
      self.__balance -= amount

  def __repr__(self):
    return f"Account:#{self.account_number}"

  def __str__(self):
    return f"Account no. :{self.account_number} | Account Holder : {self.account_holder.username.capitalize()}"
# ------------------------------------- Profile ------------------------#
def profile_view():
  global active_user 
  print(f"Welcome dear {active_user.username}.")
  menu = """
  1. Display Details
  2. Withdraw money
  3. Deposit Money
  4. Create Bank Account
  0. Logout
  """
  
  try:
    choice = int(input(menu))
  except:
    print("Wrong input... Try again")
    return profile_view()
  match choice:
    case 1:
      accounts = Account.fetchAccounts(active_user)
      if len(accounts) == 0:
        print("No bank accounts associated with this user.")
        return profile_view()
      for account in accounts:
        print("---"*10)
        account.display()
      return profile_view()

    case 2:
      # withdraw
      accounts = Account.fetchAccounts(active_user)
      if len(accounts) == 0:
        print("No bank accounts associated with this user.")
        return profile_view()
      else:
        for account in accounts:
          print(f"Account :{account}")
        print("Choose the account to withdraw from.")
        try:
          account_number = int(input("Enter account no.:"))
          amount = int(input("Enter amount:"))
          account = Account.getAccountById(account_number)
          print(account)
          try:
            account.withdraw(amount)
          except ValueError:
            print("Insufficient Balance")
            return profile_view()
          print(f"Withdrawing Rs.{amount} from #{account_number}")
        except:
          print("Check your input. Try again.")
          return profile_view()
      return profile_view()

    case 3:
      print("Account Deposit")
      accounts = Account.fetchAccounts(active_user)
      if len(accounts) == 0:
        print("No bank accounts associated with this user.")
        return profile_view()
      else:
        for account in accounts:
          print(f"Account :{account}")
        print("Choose the account to deposit into.")
        try:
          account_number = int(input("Enter account no.:"))
          amount = int(input("Enter amount:"))
          account = Account.getAccountById(account_number)
          print(account)
          account.deposit(amount)
          print(f"Deposited Rs.{amount} into #{account_number}")
        except:
          print("Check your input. Try again.")
          return profile_view()


      return profile_view()
    
    case 4:
      print("Creating account...")
      account = Account(active_user)
      print("Account created successfully.")
      return profile_view()
      
    case 0:
      print("Logging out...")
      active_user = None 
      return app()
    
    case _:
      print("Wrong input. Try again")
      return profile_view()

      
# ------------------------------------- Authentication ---------------- #

def login_page():
  clr_screen()
  wait(5)
  clr_screen()
  print("Login with your credentials : ")
  print("---#---"*10)

  username = input("Enter your username\t:\t")
  password = getpass.getpass("Enter your password\t:\t")
  for user in User.users:
    if user.username == username:
      if user.getPassword == password:
        print("Logging in...")
        
        global active_user
        active_user = user
        return profile_view()
      else:
        print("Wrong credentials...")
        break


def register_page():
  clr_screen()
  wait(5)
  clr_screen()
  print("Register your account here : ")
  print("---#---"*10)
  username = input("Enter your username\t:\t")
  password = getpass.getpass("Enter your password\t:\t")
  cnfrm_password = getpass.getpass("Repeat your password\t:\t")
  if password == cnfrm_password:
    print("Registering...")
    user = User(username, password)
    return login_page()
  else:
    print("Passwords didn't match. Try again...")
    return register_page()


# ----------------------------- Main App --------------------------------- #

def app():
  clr_screen()
  wait(3)
  clr_screen()
  print("Welcome to Bank Ease")
  menu = """
  1. Login
  2. Register
  0. Exit
  """
  try:
    choice = int(input(menu))
  except:
    print("Check your input! It must be a valid choice.")
    return app()
  
  match choice:
    case 1:
      login_page()
    case 2:
      register_page()
    case 0:
      print("Exiting...")
      return 
    case _:
      print("Please check the input...")
      return app()

app()

