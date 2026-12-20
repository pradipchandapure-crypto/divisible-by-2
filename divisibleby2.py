# Pradip : Write a program to check the if the number is divisible by 2 or not

n = int(input("Enter the number : "))
a = n // 2

if (n % 2 == 0):
    print(f"The number {n} is divisible by 2")
    print(f"{n } / 2 = {a}")
else: 
    print(f"The number {n} is not divisible by 2")