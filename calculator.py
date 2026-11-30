def add(a, b):
  return a + b

def substract(a, b):
  return a - b

def multiply(a, b):
  return a * b

def divide(a, b):
  if b == 0:
    return "Can't divide by zero"
  return a / b
1
again = "yes"

while again == "yes":
  try:
    a = int(input("Add First Number:"))
    b = int(input("Add Second Number:"))
  except ValueError:
    print("Please enter a valid number.")
    continue
  operation = input("Operations(+, -, *, /):")
  if operation == "+":
    result = add(a, b)
  elif operation == "-":
    result = substract(a, b)
  elif operation == "*":
    result = multiply(a, b)
  elif operation == "/":
    result = divide(a, b)
  else:
    print("Something went wrong.")

  print("Result:", result)
  again = input("Continue(yes/no)?:")

print("Goodbye!")