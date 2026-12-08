
'''word=input()
vowels=0
consonants=0
for ch in word:
    if ch.lower() in "aeiou":
        vowels+=1
    else:
        consonants+=1
print("Vowels:",vowels)
print("Consonants:",consonants)'''


'''word=input()
found=False
for ch in word:
    if word.count(ch)==1:
        print(ch)
        found=True
        break
if not found:
    print("No Unique Character")'''


'''s=input()
result=" "
for ch in s:
    if ch not in result:
        result+=ch
print(result)
'''


'''word=input()
result=""
for ch in word:
    if 'a' <=ch <='z':
        result+=chr(ord(ch)-32)
    elif 'A' <=ch <='Z':
        result+=chr(ord(ch)+32)
    else:
        result+=ch
print(result)'''


'''name=input()
words=name.split()
result=""
for word in words:
    results+=word'''
'''sentence=input()
words=sentence.split()
result=[]
for word in words:
    result.append(word[::-1])
print(" ".join(result))'''


sentence=input()
words=sentence.split()
largest=words[0]
for word in words:
    if len(word)>len(largest):
        largest=word
print(largest)














































