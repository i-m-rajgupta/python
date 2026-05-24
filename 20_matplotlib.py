import pandas as pd
import matplotlib.pyplot as plt

data = pd.read_csv('user.csv')
# print(data)
profession_count = data.profession.value_counts()
print(profession_count)

# plt.plot(data.id , data.salary)
# plt.bar(data.id,data.salary)
plt.scatter(data.id,data.salary)


# plt.xlabel('id')
# plt.ylabel('salary')
# plt.title('Employee salary')

plt.bar(profession_count.index,profession_count.values)
plt.xlabel('Profession')
plt.ylabel('Count')
plt.title('Profession Count')
plt.show()

