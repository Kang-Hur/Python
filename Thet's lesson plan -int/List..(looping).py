#Loops - (Indefinite/Definite)(For/While)

#for variable_name in <iterables>:
# <loop body>

fruits = ['Apple','Orange','Banana']
for fruit in fruits:
    print(fruit)
    print(fruit+"Pie")

numbers = [4,7,2,5,33,9,4]
for number in numbers:
    if (number % 2 == 0):
      print(f"{number} is Even")
    else:
      print(f"{number} is Odd")

numbers = [4,6,11,8,12]
for number in numbers:
  if(number > 10):
     print(number)
     break
  
#this is to get the first number larger than 10 in the list

numbers = [4,6,11,8,12]
for number in numbers:
   if (number >= 10):
      continue
   print(number)

#this is to get all numbers in the list smaller than 10


#boolean expression - true or false

#while(boolean_expr):
#   <loop body>
#this loop will keep iterating while the boolean expression(condition) is true


list =[1,2,3,4,5]
index = 0

while index < len(list):
   current_item = list[index]
   print(current_item)
   index += 1 

#list comprehensions - how to compress the line above to one line

# numbers = [4,7,3,5,33,9,4]
#  for number in numbers:
#    print(number)

# [print(number) for number in numbers]

fruits = ['Apple','Orange','Banana']
fruit_name_lengths = [len(fruit) for fruit in fruits]
print(fruit_name_lengths)

fruits.clear()
print(fruits)
#some different methods and functions 
# clear() - removes all items from a list
# len(list) - get the length of a list
# max(list) - returns the largest number in the list
# min(list) - returns the smallest number in the list

numbers = [3,65,88,991,40]
largest_number = max(numbers)
print(largest_number)
smallest_number = min(numbers)
print(smallest_number)

#prompt the user to provide 4 fruits

first_fruit = input("Enter the first fruit: ")
second_fruit = input("Enter the second fruit: ")
third_fruit = input("Enter the third fruit: ")
fourth_fruit = input("Enter the fourth fruit: ")

fruits = [first_fruit, second_fruit, third_fruit]

fruits.append(fourth_fruit)
fruits.remove(second_fruit)

print("The first fruit in the list is " + fruits[0])
print("The last fruit in the list is " + fruits[-1])
fruits_uppercase =[fruit.upper() for fruit in fruits]

for fruit in fruits_uppercase:
  print(fruit)