count =  0 
s = input("enter number : ")
i = 0
while i < len(s):
    if i + 1 < len(s): 
        pair = s[i] + s[i+1]
        if pair =='CM':
            count+=900
            i += 2
            continue

        elif pair =='CD':
            count+=400
            i += 2
            continue

        elif pair =='XC':
            count+=90
            i += 2
            continue

        elif pair =='XL':
            count+=40
            i += 2
            continue
    
        elif pair =='IX':
             count+=9
             i += 2
             continue
    
        elif pair =='IV':
             count+=4
             i += 2
             continue

    

    if s[i] =='M':
        
        count +=1000
    elif s[i] =='D':
        
        count +=500
    elif s[i] =='C':
        
        count +=100
    elif s[i] =='L':
        
        count +=50
    elif s[i] =='X':
        
        count +=10
    elif s[i] =='V':
        
        count +=5
    elif s[i] =='I':
        
        count +=1
    i+=1

print(count)





