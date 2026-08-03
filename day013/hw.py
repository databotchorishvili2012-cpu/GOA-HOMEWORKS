# if-else statement გამოიყენება იმისთვის,რომ პროგრამამ მიიღოს გადაწყვეტილება პირობის მიხედვით.
#age = 18
#if age >= 18:
#    print("სრულწლოვანი ხარ")
#else:
#    print("არასრულწლოვანი ხარ")
num = int(input ("Enter a number: "))
num1 = int(input ("Enter another number: "))
if num > num1:
    print("The first number is greater than the second number")
else:
    print("The first number is less than or equal to the second number")

num = int(input ("Enter a number: "))
if num > 100:
    print("The number is greater than 100")
else:
    print("The number is less than or equal to 100")

name = input("Enter your name: ")
if name == "nika":
    print("Hello, nika!")
else:
    print("stranger user")

temp = int(input("Enter the temperature in Celsius: "))
if temp < 0:
    print("it's freezing.")
else:
    print("it's not freezing.")

price = float(input("Enter the price of the item: "))
if price > 100:
    print("you deserve a discount.")
else:
    print("you don't deserve a discount.")

num2 = int(input("Enter a number: "))
if num2 == 0:
    print("The number is zero.")
else:
    print("The number isn't zero.")

balance = float(input("Enter your bank account balance: "))
if balance >= 50:
    print("You have enough balance.")
else:
    print("You don't have enough balance.")