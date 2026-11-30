balance = 1000
history = []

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
    amount = int(input("How Much?:"))
    balance = deposit(balance, amount)
    history.append(f"Deposit, {amount}")
  elif menu == "3":
    amount = int(input("How Much?:"))
  if amount <= balance:
    balance = withdraw(balance, amount)
    history.append(f"Withdraw, {amount}")
  elif menu == "4":
    show_history(history)
  elif menu == "5":
    running = False
    print("Goodbye!")