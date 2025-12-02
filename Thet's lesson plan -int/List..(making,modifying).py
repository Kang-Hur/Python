#Making a list

#Class names
class_names = ["Thomas","Henderson","Stephanie","Tim"]
print(class_names[2])


print(class_names[0:2])
#Index of a list starts from 0
#supposed only accessing the first 2 elements, end index is excluded so use (0:2)

#Fruits
fruits = ["Apple","Pear","Watermelon","Papaya","Strawberry"]
print("Third fruit in the list:", fruits[2] )
print("First three fruits in the list:", fruits[:3])
# if starting from the first index need not put [0:3]
# [1:] means starting from 2nd index, all the way to the last

#Modifying an element/List
class_names[2]="Jed"
print(class_names)
#everytime u modify an element, have to print to register the code

aev_members = ["Thet","Ding","Jed","Enson","Kang"]
print("current aev bunk members: ", aev_members)

new_member = input("who is coming back today: ")

aev_members.append(new_member)
print("new current aev bunk members: ", aev_members)
#appends adds the element to the end of the list
#if it is a function use (), use [] if it a list or indices

fruits.insert(2, "coconut")
print(fruits)
#insert adds the element at the selected index, in this case is index 2



#pop(index) - removes  element at specified index. if no index given, removes last element
#del list[index] - Removes element at the specified index
#remove(element) - Removes the specified element

fruits.pop()
print(fruits)

del fruits[3]
print(fruits)

fruits.remove('Apple')
print(fruits)

