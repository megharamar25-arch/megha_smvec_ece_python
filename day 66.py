word="Programming"
char='g'
first=word.find(char)
last=word.rfind(char)
if char==-1:
    print("Character not found")
else:
    print("Character first position",first)
    print("Character second position",last)
    
