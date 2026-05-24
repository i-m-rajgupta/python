user_list = ['Alex','Raju','Shyam']
print(user_list)
print(user_list[0])
print(user_list[1])
print(user_list[2])

#Adding the new value
user_list.append('James')
print(user_list)

#Deleting the existing value
user_list.remove('Raju')
print(user_list)

#Modifying the value
user_list[1] = 'Rohan'
print(user_list)

#Inserting the value at specified index
user_list.insert(1,'Sohan')
print(user_list)

#Deleting the user from list
del user_list[0]
print(user_list)

#Calculating the length of the list
print(len(user_list))

#Sorting the list in ascending order
user_list.sort()
print(user_list)

#Sorting the list in reverse order
user_list.sort(reverse=True)
print(user_list)

user_list.reverse()
print(user_list)

#Pop also give the data which is deleted after the deletion whereas remove
#does not give it
data = user_list.pop()
print(user_list)
print(data)
user_list.pop(1)
print(user_list)

#Slicing the list
#Printing the starting two 
user_list = ['Sohan','Ram','Trisha ','Rohan']
print(user_list[0:2])
print(user_list[:2])

#Printing the values after second index
print(user_list[2:])

#Printing the value from middle
print(user_list[1:3])

#Printing the last two items
print(user_list[-2:])

#Numeric list
marks = [2,8,6,9,7,4,6,7]
print(marks)
print(min(marks))
print(max(marks))
print(sum(marks))

mix_list = ['Ayu',25.34,'Rohan']
print(mix_list)
# print(sum(mix_list))