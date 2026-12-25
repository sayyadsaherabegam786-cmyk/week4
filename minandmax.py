n = int(input("Enter how many numbers: "))
numbers = []
for i in range(n):
    num = int(input("Enter a number: "))
    numbers.append(num)
print("Minimum number:", min(numbers))
print("Maximum number:", max(numbers))
