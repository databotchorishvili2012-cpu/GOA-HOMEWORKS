#ინდექსინგით ბოლოდან შეგვიძლია ელემენტები ბოლოდან პირველამდე ამოწერა.ბოლო ელემენტის ინდექსია -1, ბოლოსწინა  -2 და ა.შ.

numbers = [10, 20, 30, 40, 50, 60, 70, 80]

print(numbers[:4])
print(numbers[-3:])
print(numbers[2:6])
print(numbers[::-1])

word = "PYTHONPROGRAMMING"

print(word[:6])
print(word[6:])
print(word[:5])
print(word[-5:])
print(word[::-1])

letters = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h']

print(letters[-1])
print(letters[-4:])
print(letters[:-2])
print(letters[3:6])
print(letters[::-1])

numbers = [1, 2, 3, 4, 5, 6]

numbers[2:4] = [30, 40]
numbers[:3] = [10, 20, 30]
numbers[len(numbers):] = [7, 8]

print(numbers)