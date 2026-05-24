
for i in 1,2,3,4:
    print(i)

#For loop with list
user_list = ['Mahesh','Ramesh','Suresh']
for user in user_list:
    print(user)

#For loop with dictionary

age_info = {
    'Ramesh':45,
    'Mahesh':53,
}

for name,age in age_info.items():
    print("Age of "+name,age)

for name in age_info.keys():
    print(name)
for age in age_info.values():
    print(age)

for num in range(1,11):
    print(num)