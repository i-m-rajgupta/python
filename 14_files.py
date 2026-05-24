#w is used for write and a is used for append
with open('user_info.txt','a') as file:
    file.writelines('Guest\n')

with open('user_info.txt','r') as file:
    content = file.readlines()

for line in content:
   print(f'Welcome ,{line.rstrip()}')