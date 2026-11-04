lim = int(input("Enter the limit: "))
for row in range(1, lim + 1):
    for space in range(1, lim - row + 1):
        print(" ", end="")
    for colm in range(1, 2 * row):
        print("*", end="")
    print()
