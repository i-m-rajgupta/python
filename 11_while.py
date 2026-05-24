
user_input = ''

while user_input != 'q':
    user_input = input("Enter a number or q for quit : ")
    if user_input.isdigit():
        if int(user_input) % 2 == 0:
            print("Even Number")
        else:
            print("Odd Number")

num = int(input("Enter a number : "))
count = 0
while count < num:
    print(count+1)
    count += 1

active = True

while active:
    msg = input("Enter your msg or exit : ")
    if msg == "exit":
        active = False
    else:
        print(f"Your msg : {msg}")

list = [1,8,29,5,29,86,55]
count = 0

while count < len(list):
    if list[count] == 29:
        list.remove(29)
    else:
        count += 1

print(list)

opr = int(input("Enter 0 for break and 1 for continue when 3 occurs : "))
#break and continue
if opr != 0 and opr != 1:
    print("Invalid Input")
else:
    for n in range(1,11):
        if n == 3:
            if opr == 1:
                continue
            else:
                break
        print(n)

