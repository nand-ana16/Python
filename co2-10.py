#10. Use List comprehensions:
#(a) Generate positive list of numbers from a given list of integers

numbers=[-5, 3, -2, 7, 0,-1, 8]

print("The list of integers:", numbers)

positive_numbers= [num for num in numbers if num > 0]

print("Positive numbers:",positive_numbers)


#(b) Square of N numbers


n=int(input("Enter how many numbers: "))

numbers = []

for i in range(n):

    num=int(input(f"Enter number {i+1}: "))

    numbers.append(num)

squares = [x**2 for x in numbers]

print("Squares of the numbers:", squares)

#(c) Form a list of vowels selected from a given word

word= input("Enter a word: ")

vowels=[char for char in word if char.lower() in 'aeiou']

print("Vowels in the word:", vowels)

#(d) List ordinal value of each element of a word (Hint: use ord() to get ordinal values)

word= input("Enter a word: ")
ordinals=[ord(char) for char in word]
print("Ordinal values:", ordinals)


