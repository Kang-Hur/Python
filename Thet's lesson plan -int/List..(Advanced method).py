#sorting through lists

# numbers =[3, 1, 4, 1, 5, 9, 2]
# numbers.sort(reverse = False)
# Output: [1, 1, 2, 3, 4, 5, 9]

# numers.sort(reverse = True)
# Output: [9, 5, 4, 3, 2, 1, 1]

# words = ['banana', 'apple', 'cherry']
# words.sort(reverse = False)
# Output: ['apple', 'banana', 'cherry']

# words.sort(reverse = True)
# Output:['cherry', 'banana', 'apple']

# .reverse(): reverse the current order of the list

numbers = [4, 2, 6, 7, 1, 3, 5, 8, 9, 10]
numbers.sort(reverse = True)
print(numbers)
numbers.sort(reverse = False)
print(numbers)

words = ["pineapple", "football", "zebra", "basketball", "apple"]
words.sort(reverse = True)
print(words)

#Slicing - my_list[start_index:end_index] end index not included in slice

box_of_snacks = ["Apple", "Banana", "Chocolate", "Potato Chips"]
print(box_of_snacks[0:2])

fruits = ["apple", "banana", "orange", "grape", "strawberry", "pineapple"]
last_3_fruits = fruits[3:6]
print(last_3_fruits)