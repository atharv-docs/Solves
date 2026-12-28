n=int(input())
p=0
for i in range(n):
    L=list(map(int,input().split()))
    c=0
    for i in L:
        if i==1:
            c+=1
    if c>=2:
        p+=1
print(p)