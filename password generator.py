import random

characters="abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ1234567890"

length=int(input("enter password length:"))

password=""

for i in range(length):
    password=password+random.choice(characters)

print("Generated Password:",password)

if length<6:
    print()
    print("password strength:weak")
elif length<10:
    print()
    print("password strength:medium")
else:
    print()
    print("password strength:strong")
