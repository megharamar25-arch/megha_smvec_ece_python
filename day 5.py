'''n=int(input("Enter a number:"))
target=int(input())
n=abs(n)
count=0
if n==0 and target ==0:
    count=1
while n>0:
    digit=n%10
    if digit==target:
        count+=1
    n//=10
print(count)'''


'''n=int(input())
original=n
total=0
while n>0:
    digit=n%10
    total+=digit
    n//=10
if original > 0 and original % total==0:
    print("HARSHAD NUMBER")
else:
    print("NOT HARSHAD NUM")'''


'''n=int(input())
i=2
while n>1:
    if n%i==0:
        print(i,end=" ")
        n//=i
    else:
        i+=1'''


'''n=int(input())
candidate=n+1
while True:
    temp=candidate
    reverse=0
    while temp > 0:
        digit=temp % 10
        
        reverse= reverse * 10 + digit
        temp //= 10
    if candidate==reverse:
        print(candidate)
        break
    candidate+=1'''

n=int(input())
for i in range(1,n+1):
    for j in range(n-i):
        print("",end=" ")
    for j in range(i):
        print("*",end=" ")
    print()





























    
