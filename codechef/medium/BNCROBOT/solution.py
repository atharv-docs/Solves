t=int(input())
out=[]
for _ in range(t):
    n,w,q=map(int,input().split())
    s=input().strip()
    m0=w>>1
    m1=(w-1)>>1
    a=[0]*(n+1)
    b=[m0]*(n+1)
    d=[0]*(n+1)
    c=[0]*(n+1)
    e=[m1]*(n+1)
    f=[0]*(n+1)
    la,lb,ld=0,m0,0
    lc,le,lf=0,m1,0
    r0=0
    for i,ch in enumerate(s,1):
        if r0==0:
            x0=0 if ch=='R' else -1
            l0=m1
            x1=1 if ch=='R' else 0
            l1=m0
        else:
            x0=1 if ch=='R' else 0
            l0=m0
            x1=0 if ch=='R' else -1
            l1=m1
        la+=x0
        lb+=x0
        ld+=x0
        if lb<0:
            la=lb=0
        elif la>l0:
            la=lb=l0
        else:
            if la<0:
                la=0
            if lb>l0:
                lb=l0
        a[i]=la
        b[i]=lb
        d[i]=ld
        lc+=x1
        le+=x1
        lf+=x1
        if le<0:
            lc=le=0
        elif lc>l1:
            lc=le=l1
        else:
            if lc<0:
                lc=0
            if le>l1:
                le=l1
        c[i]=lc
        e[i]=le
        f[i]=lf
        r0^=1
    for _ in range(q):
        k,y=map(int,input().split())
        u=y>>1
        if (y^k)&1:
            lo=c[k]
            hi=e[k]
            sh=f[k]
            m=m1
        else:
            lo=a[k]
            hi=b[k]
            sh=d[k]
            m=m0
        if u<lo or u>hi:
            out.append('0')
        elif lo==hi:
            out.append(str(m+1))
        elif u==lo:
            out.append(str(lo-sh+1))
        elif u==hi:
            out.append(str(m-hi+sh+1))
        else:
            out.append('1')
print('\n'.join(out))