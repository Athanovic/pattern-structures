for i in range(6):
    for j in range(7):
        if ((j == 1 or j == 5) and i < 3) or \
           ((i == 0 and j in [2, 3, 4])) or \
           (i - j == 2) or (i + j == 8):
            print("*", end="")
        else:
            print(" ", end="")
    print()
