s=input()
v=0
c=0
d=0
for ch in s:
    if ch.isalpha():
        if ch in 'aeiouAEIOU':
            v+=1
        else:
            c+=1
    elif ch.isdigit():
        d+=1
        
print("Vowels:",v)
print("Consonants:",c) 
print("Digits:",d)