'''n=int(input()
)
m=int(input())
for i in range(n):
    for j in range(m):
        attendance=(input())
        print(attendance,end=" ")
    print()'''



'''n=int(input())
m=int(input())
for i in range(1,n+1):
    print("Table:",i)
    for j in range(1,m+1):
        print(i,"x",j,"=",i*j)
    print()'''


'''c=int(input())
r=int(input())
seat=101
for i in range(c):
    for j in range(r):
        print(seat,end=" ")
        seat+=1
    print()'''

'''n=int(input())
h=int(input())
for i in range(1,n+1):
    print(total,i*h)
    total+=1
print()'''

total=0
for i in range(1,6):
    hours=int(input())
    total=total+hours
print("Total:",total)
