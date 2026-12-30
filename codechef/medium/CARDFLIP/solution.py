for i in range(int(input())):
    n=int(input())
    s=0
    x=[]
    y=[]
    for _ in range(n):
        a,b=map(int,input().split())
        if a>b:
            s+=b
            x.append(a-b)
        else:
            s+=a
            y.append(b-a)
    lx,ly=len(x),len(y)
    if lx:
        kx=min(lx,ly+1)
        ky=min(lx,ly)
        x.sort(reverse=True)
        y.sort(reverse=True)
        s+=sum(x[:kx])+sum(y[:ky])
    print(s)