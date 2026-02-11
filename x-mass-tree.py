height = 5

# Tree leaves
for i in range(height):
    for j in range(height - i - 1):
        print(" ", end="")
    for k in range(2 * i + 1):
        print("*", end="")
    print()

# Tree trunk
for i in range(2):
    for j in range(height - 1):
        print(" ", end="")
    print("|")
