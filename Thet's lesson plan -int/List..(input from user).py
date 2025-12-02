# if/else condition is for one condition only

#expression      IF condition1         ELSE expression2
#this is for more than 1 condition

numbers = [2,11,6,97,52,50]

# for number in numbers: 
#     if(number > 10):
#         print(number)

[print(number) for number in numbers if number > 10]


numbers = [4,7,2,5,33,9,4]

# for number in numbers:
#     if(number % 2 == 0):
#         print('Even')
#     else:
#         print('Odd')

[print('Even') if number % 2 == 0 else print('Odd') for number in numbers]


# Given a list of numbers, create a new list of strings, where it appends 'even' if the number is even and 'odd' if the number is odd

# numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
# for number in numbers:
#     if(number % 2 ==0):
#        print( f"{number} is 'Even'")
#     else:
#        print( f"{number} is 'Odd'")

numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
categorized_numbers = [f"{num} is Even" if num % 2 == 0 else f"{num} is Odd" for num in numbers]
print(categorized_numbers)


#Nested Lists - One large group that holds smaller groups 

box_of_snacks = [["Apple", "Banana"], ["Potato Chips", "Tortilla Chips"]]
for smaller_boxes in box_of_snacks:
    for snack in smaller_boxes:
        print(snack)

nested_lists = [[1, 2, 3],[4, 5, 6],[7, 8, 9]]
number_5 = nested_lists[1][1]
number_7 = nested_lists[2][0]
print(number_5)
print(number_7)

#print the numbers in the nested list with a for loop
nested_lists = [[1, 2, 3],[4, 5, 6],[7, 8, 9]]
for inner_list in nested_lists:
    for num in inner_list:
        print(num)



