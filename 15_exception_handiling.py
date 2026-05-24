
print(10+2)

try:
    print(10/0)
except ZeroDivisionError:
    print("Division by zero is not allowed")

print(10*2)
print(10-2)

try:
    with open('user_info.txt') as file:
        content = file.readlines()
        # print(10/0)
except Exception as e:
    print("File not found")
    print(e,type(e))
else:
    for line in content:
        print(f"Welcome ,{line.rstrip()}")
finally:
    print("DB closed")
