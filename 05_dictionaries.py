marks = {
    'Hindi' : 80,
    'English' : 70,
    'Science' : 60,
}

print(marks)
print(type(marks))

print(marks['Hindi'])
print(marks['English'])

# print(marks['Math'])
print(marks.get('Math'))
print(marks.get('English'))

#Adding the key value after initialization
marks['Maths'] = 100
print(marks)

#Editing the value in the existing key
marks['English'] = 80
print(marks)

#Deleting the key values pair in dictionary
del marks['English']
print(marks)

#Length of the dictionary
print(len(marks))

