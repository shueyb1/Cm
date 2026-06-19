n = int(input())
s = input()
count = 0
for i in range(1,n):
    if s[i] == s[n-i]:
        count +=1
print(count)    
    
