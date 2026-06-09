print("Hello, you are welcome to use our calculator: ")
print("This calculator support the following opperation \"+ - * /\"")

operation = input("please enter the operation you want: ")
first_term = float(input("please enter the first side: "))
second_term = float(input("please enter the second side: "))
if operation == "+":
  print(first_term + second_term)
elif operation == "-":
  print(first_term - second_term)
elif operation == "*":
  print(first_term * second_term)
elif operation == "/":
  if second_term == 0:
    print("ERROR, we cannot divide by 0")
  else:
    print(first_term / second_term)
else:
  print("ERROR, enter a valid input.")


