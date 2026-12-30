t=int(input())
for i in range(t):
    n=int(input())
    a=list(map(int,input().split()))
    used=bytearray(n+1)
    p=[]
    pref_max=0
    suff_min=1
    ok=True
    for x in a:
        b=x-suff_min
        if b<=2*pref_max:
            val=b-pref_max
        else:
            if b&1:
                ok=False
                break
            val=b>>1
            pref_max=val
        if val<1 or val>n or used[val]:
            ok=False
            break
        used[val]=1
        p.append(val)
        while suff_min<=n and used[suff_min]:
            suff_min+=1
    if ok:
        print(*p)
    else:
        print(-1)