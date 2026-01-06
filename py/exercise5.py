# Multiplication Table Generator

number = int(input("Enter a number: "))

print("Multiplication Table for", number)
print("--------------------------")

for i in range(1, 11):
    print(number, "x", i, "=", number * i)


# 2. Write a program that finds all prime numbers up to a given number.
limit = 20  # Change this to any number you want

for num in range(3, limit + 1):
    is_prime = True
    for i in range(2, num):
        if num % i == 0:
            is_prime = False
            break
    if is_prime:
        print(num)
