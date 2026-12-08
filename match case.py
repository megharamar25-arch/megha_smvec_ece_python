'''screen=input("Enter  screen name:")
match screen:
    case "home":
        print("Opening home screen")
    case "profile":
        print("Opening profile")
    case "Reels":
        print("Navigate search page")
    case _:
        print("screen not found")'''


'''hospital=input("Enter  name:")
match hospital:
    case "accident":
        print("critical")
    case "virus":
        print("high priority")
    case "normal":
        print("go home")
    case "general":
        print("next day")
    case _:
        print("enter correct category")'''



'''math=int(input("Enter a math mark"))
english=int(input("Enter a english mark"))
tamil=int(input("Enter a tamil mark"))
science=int(input("Enter a science mark"))
social=int(input("Enter a social mark"))
total=math+english+tamil+science+social
average=total/5
if (average>=90):
    print("Grade A")
elif(average>=80):
    print("Grade B")
elif(average>=70):
    print("Grade C")
elif(average>=60):
    print("Grade D")
elif(average>=50):
    print("Grade E")
else:
    print("Fail")
print(total)
print(average)'''


'''amount=float(input("Enter a price:"))
if (amount > 10000):
    discount=amount*20/100
elif (amount > 5000):
    discount=amount*10/ 100
elif (amount > 2000):
    discount=amount*5/100
final_bill=amount-discount
print(discount)
print(final_bill)'''


traffic_system=input("Enter a signal:")
match traffic_system:
    case "red":
        print("vehicles must stop")
    case "yellow":
        print("Vehicles must get ready.")
    case "green":
        print("Vehicles can move")
    
    case _:
        print("Invalid signal.")


















































