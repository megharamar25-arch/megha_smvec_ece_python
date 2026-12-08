'''for i in range(7):
    for j in range(7): 
        if ((j == 0) or(i + j == 6 and i <= 3) or(i == j and i >= 3)):
            print("*", end=" ")
        else:
            print(" ", end=" ")
    print() '''



n = 5
for i in range(n):
    for j in range(2*n-1):
        if n-i-1<=j<=n+i-1:
            print("*", end=" ")
        else:
            print(" ", end=" ")
    print()
for i in range(n-2,-1,-1):
    for j in range(2 * n - 1):
        if n-i-1<=j<=n+i-1:
            print("*", end=" ")
        else:
            print(" ", end=" ")
    print()
