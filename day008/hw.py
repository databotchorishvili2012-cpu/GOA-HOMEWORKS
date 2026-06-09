#str() int() float()- ეს ფუნქციები გამოიყენება მონაცემების ტიპების შეცვლისთვისთვის მაგ: სტრინგის რიცხვად და პირიქით
number = 25
print(number)
number = str(number)
print(number)

name = "21"
print(name)
name = int(name)
print(name)
 
num = "25"
print(num)
num = float(num)
print(num)

#მონაცემტა ტპები არის კოდის მნიშვნელობა და ფორმატი.მაგ: int - მთელი რიცხვები float - წერტილოვანი რიცხვები str - სტრინგი ანუ ტექსტი

#print("10" + "20")
#print("10" + "20") #ეს კოდი გამოიტანს შეცდომას რადგან სტრინგებს არ შეუძლიათ ერთმანეთზე დამატება

number = input("Enter a number: ")
fav_number = input("Enter your fav number: ")
number = int(number)
fav_number = int(fav_number)
print(number + fav_number)
print(number - fav_number)
print(number * fav_number)
print(number / fav_number)
print(number % fav_number)
print(number ** fav_number)
print(number // fav_number)
