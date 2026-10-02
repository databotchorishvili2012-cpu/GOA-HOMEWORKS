animals = ["lion", "tiger", "bear", "elephant", "giraffe", "monkey"]

print(animals[:4])
print(animals[-6: -2])
print(animals[:: -1])

numbers = [5, 10, 15, 20, 25, 30]

numbers[2:4] = [150,200]
print(numbers)
numbers[:-5] = [1,2]
print(numbers)

sentence = "DEVELOPER"

print(sentence[:3])
print(sentence[-3:])
print(sentence[::-1])

food = ["ვაშლი", "ბანანი", "ატამი", "მსხალი", "საზამთრო", "ნესვი"]
food[2:5:2] = ["პიცა","კეჩუპი"]
print(food)

#პითონში ინდექსაცია იწყება 0-დან რადგან პროგრამირების პირველი ელემენტი ნულოვან პოზიციაზე მდებარეობს
