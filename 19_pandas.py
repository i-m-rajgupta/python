import pandas as pd

#Fetching the data from csv file
data = pd.read_csv('user.csv')

#Printing the csv file content
print(data)

#Print only salary column
print(data.salary)

#print min,max and sum of salary
print(data.salary.min())
print(data.salary.max())
print(data.salary.sum())

#Printing the data where id is 5
print(data[data.id == 5])
#Printing the data of max salary
print(data[data.salary == data.salary.max()])

#Average Salary
print(data.salary.mean())

#Printing the full name
data_6 = data[data.id == 10]
print(data_6)
print("Full Name : "+data_6.firstname.values[0] + " " + data_6.lastname.values[0])

#CSV Data to list and dictionary
print(data.salary.to_list())
print(data.to_dict())

#Modifying the value of salary
data.loc[data.id == 10 , 'salary'] = 90000
print(data)

#Remove the data of shalyn
shalyn_idx = data.index[data.id == 11].to_list()[0]
data = data.drop(shalyn_idx)
print(data)

#Arranging in ascending order and descending
data = data.sort_values(by=['salary'])
print(data)

data = data.sort_values(by=['salary'], ascending=False)
print(data)

#Adding the new column bonus in the data
data['bonus'] = data.salary * 1.5
print(data)

#drop the salary column
data = data.drop(['bonus'], axis=1)
print(data)