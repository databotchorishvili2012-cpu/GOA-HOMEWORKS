num = int(input ("Enter a number: "))
if num > 5:
    print("The number is greater than 5")
else:
    print("The number is less than or equal to 5")

age = int(input("Enter your age: "))
if age >= 18:
    print("You are an adult.")
else:
    print("You are a minor.")

point = int(input("Enter your score: "))
if point >= 50:
    print("You passed the test.")
else:
    print("You failed the test.")

password = input("Enter your password: ")
if password == "python123":
    print("Access granted.")
else:
    print("Access denied.")