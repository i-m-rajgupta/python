f_name = 'Alex'
l_name = 'Bob'

full_name = f_name + ' ' +  l_name
print(full_name)
print(full_name.upper())
print(full_name.lower())

msg = 'hello world'
print(msg.title())

greet = 'Good Morning User'
print(greet.split())

secret = 'book,mobile,electronic_device'
print(secret.split(','))
print(secret[0])
print(secret[8])
print(secret[0:4])
print(secret[-1])

"""
In Python, the slicing syntax secret[-1:-3] will return an empty string in most cases.
secret[-1] means the last character of the string.
secret[-3] means the third character from the end.
In slicing string[start:end], Python takes characters from start index up to but not including end, moving forward in the string.
Since -1 is after -3 in forward order, the slice has no characters to return.

If you want the last two characters in reverse order, you can do:
print(secret[-1:-3:-1])
If you want the last two characters in normal order:
print(secret[-2:])
"""
print(secret[-1:-3])
print(secret[-1:-7:-1])
print(secret[-6:])

