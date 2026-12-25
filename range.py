a=int(input("Enter the starting number: "))
b=int(input("Enter the ending number: "))
even_count = 0
odd_count = 0
for i in range(a,b + 1):
    if i % 2 == 0:
        even_count += 1
    else:
        odd_count += 1
print("Total even numbers:", even_count)
print("Total odd numbers:", odd_count)
