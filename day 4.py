'''p=int(input("enter a num:"))
match (p):
    case 5:
        print("Excellent")
    case 4:
        print("Good")
    case 3:
        print("Average")
    case 2:
        print("Poor")
    case _:
        print("Invalid")'''

'''n=len(str(pin))
pin=int(input("Enter a pin:"))
if(n==pin):
    print("Access granded")
elif(n!=pin):
    print("Incorrect password")
elif(n<=4):
    print("Four high")
else:
    print("INvalid")'''

'''for i in range(0,11):
    print(i)'''

'''i=1
while i<=10:
    print(i)
    i+=1'''


'''i=2
while i<=30:
    print(i)
    i+=2'''
'''i=1
while i<=30:
    print(i)
    i+=2'''
'''n=10
i=1
total=0
while i<=n:
    total+=i
    i+=1
print(total)'''


'''for i in range(11,0,-1):
    print(i)'''

'''word="python"
for i in word:
    print(i)'''


'''a=[10,20,30]
for i in a:
    print(i)'''


'''n=576
reverse=0
while n>0:
    digit=n%10
    reverse=reverse*10+digit
    n//=10
    print(reverse)'''


'''n=5
factorial=1
for a in range(1,n+1):
    factorial *=a
print(factorial)'''


'''n=int(input())
for i in range(1,11):
    print(n,"x",i,"=",n*i)'''


'''n=int(input())
a=0
b=1
for i in range(n):
    print(a,end=" ")
    c=a+b
    a=b
    b=c'''

'''n=int(input("Enter a number:"))
count=0
if n<2:
    print("Not prime")
else:
    for i in range(1,n+1):
        if n%i==0:
            count=count+1
    if count==2:
        print("Prime")
    else:
        print("Not prime")'''

'''n=int(input())
total=0
for i in range(1,n):
    if(n%i==0):
        total+=i
    elif(total==n):
        print("perfect number")
    else:
        print("not perfect nummber")'''


'''n=int(input("Enter a number:"))

count=0
if n==0:
    count=1
else:
    while(n>0):
        count+=1
        n//=10
print(count)'''

a="Hello"
count=0
for i in a:
    if i in "aeiouAEIOU":
        count=1
    print(count)







































