n = int(input("Enter any  number:" ))
print(n)
for i in range(n):
    for j in range(i+1):
        print("*", end=" ")
    print()
