num1 = float (input( Enter first number :))
num2 = float (input ( Enter second number :))
result = num1 + num2 
print ( "Result:", result )
#Subtraction
result2 = num1 - num2
print ("Subtraction:", result2)
result3 = num1 * num2
print(" Multiplication:",result3)
result4 = num1 / num2
print (" Division:", result4)
print ( " 1. Addition")
print (" 2. Subtraction ")
print (" 3. Multiplication")
print (" 4. Division")
choice = input ( choose an operation (1-4):")
if choice == "1":
  print ( "Addition:", num1+ num2)
elif choice ==  "2":
  print ("Subtraction:",num1- num2)
elif choice =="3":
  print ( " Multilpication:", num1*num2)
elif choice == "4":
  if num2 !=0:
  print ( "Division :", num1/num2 )
  else :
  print ( "cannot be divide by zero" )
else :
print: ("Invalid choice")
def "greet"():
 print (" Welcome to my calculator")
greet()
def add (a, b):
  return a+b 
result = add (10, 5)
print (result)
def subtract (a, b):
return a_b
result = subtract (10, 5)
print (result)
def multiply (a, b):
return a*b
result = multiply (10, 5)
print (result)
def division (a, b):
  if b!= 0:
return (a/b)
 else :
return " Canot divide by zero"
result = divide (10, 5)
print (result)
def get_numbers():
  a= float (input("Enter the first number:" ))
  b= float (input("Enter the second number:")):
return a, b
num1, num2 = get_numbers():
print (num1, num2) 
def calculates ( a, b choice):
  if choice == "1":
return a+b
elif choice == "2":
return a-b
elif choice == "3":
return a*b
elif choice == "4":
if b != 0:
  return a/b 
else :
return (cannot divide by zero )
else:
return (invalid choice)
num1, num2 = get_numbers():
print ("1. Addition")
       print ("2. Subtraction")
       print ("3. Multiply")
       print ("4. Divide")
choice = input("choose an operstion:")
result = calculate ( num1, num2, choice )
print ("Result":,result)










  
