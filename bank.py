balance = 1000
history = []

def get_number(prompt):
  while True:
    try:
      return int(input(prompt))
    except ValueError:
      print("Please enter a valid number.")


def deposit(balance, amount):
  return balance + amount

def withdraw(balance, amount):
  if amount > balance:
    print("Not Enough.")
    return balance
  else:
    print("Operation Done Succesfully.")
  return balance - amount

def show_history(history):
  if len(history) == 0:
    print("No Operations Yet.")
  else:
    for number, record in enumerate(history, 1):
      print(f"{number}. {record}")

running = True

while running:
  print("1.Show Balance")
  print("2.Deposit")
  print("3.Withdraw")
  print("4.History")
  print("5.Exit")
  menu = input("Choose the point:")

  if menu == "1":
    print(balance)
  elif menu == "2":
    amount = get_number("How Much?:")
    balance = deposit(balance, amount)
    print(balance)
    history.append(f"Deposit, {amount}")
  elif menu == "3":
    amount = get_number("How Much?:")
    if amount <= balance:
     balance = withdraw(balance, amount)
     print(balance)
     history.append(f"Withdraw, {amount}")
    else:
     print("Not Enough.")
  elif menu == "4":
    show_history(history)
  elif menu == "5":
    running = False
    print("Goodbye!")