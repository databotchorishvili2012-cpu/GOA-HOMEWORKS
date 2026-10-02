#Indexing გამოიყენება ერთი კონკრეტული ელემენტის მისაღებად მაგალითად: text[2]  იღებს მხოლოდ ერთ სიმბოლოს.
#Slicing  გამოიყენება რამდენიმე ელემენტის/სიმბოლოს ამოსაღებად მაგალითად: text[1:4]  იღებს 1-დან 3-ე ინდექსამდე.

text = "Python"
print(text[:3])
print(text[3:])
print(text[1:4])

numbers = [10, 20, 30, 40, 50, 60]
print(numbers[:3])
print(numbers[-3:])
print(numbers[1:5])

text = "PythonProgramming"
print(text[2:10])   
print(text[:6])
print(text[6:])  
print(text[::-1])  
print(text[::3])
print(text[-5:])

fruits = ["apple", "banana", "orange", "kiwi", "mango"]
print(fruits[1:4])

#[:end] — იწყებს დასაწყისიდან და მიდის end-მდე (end არ შედის).
#[start:] — იწყებს start-იდან და მიდის ბოლომდე.
#[:] — იღებს ყველა ელემენტს.
