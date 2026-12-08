'''n=2
for i in range(n):
    for j in range(n):
        if i == 0 or i == n-1 or j == 0 or j == n-1:
            print("*",end=" ")
        else:
            print(" ",end=" ")
    print()'''



'''for i in range(7):
    for j in range(7):
        if (((j == 0 or j == 6)  and i!=0) or (i==0 and 0<j<6) or (i==3)):
            print("*",end=" ")
        else:
            print(" ",end=" ")
    print()'''



for i in range(7):
    for j in range(7):
        if (((j == 0 or j == 6)  and i!=0) or (i==0 and 0<j<6) or (i==3)):
            print("*",end=" ")
        else:
            print(" ",end=" ")
    print()



    

