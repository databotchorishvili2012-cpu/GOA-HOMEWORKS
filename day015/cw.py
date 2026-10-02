num = input("Enter a number from 1 to 7: ")
if num == "1":
    print("Monday")
elif num == "2":
    print("Tuesday")
elif num == "3":
    print("Wednesday")
elif num == "4":
    print("Thursday")
elif num == "5":
    print("Friday")
elif num == "6":
    print("Saturday")  
elif num == "7":
    print("Sunday") 
else:
    print("idk what that day is")

num1 = input("Enter a number: ")
num1 = int(num1)
if num1 <= 50:
    print(num1 * 5)
else:
    print(num1 ** 2)

password = input("Enter a password: ")
if password == "goa123":
    print("Access granted")
else:
    print("Access denied")
    