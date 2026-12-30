t=int(input())
out=[]
for _ in range(t):
    n=int(input())
    g=[[] for _ in range(n+1)]
    for i in range(n-1):
        u,v=map(int,input().split())
        g[u].append((v,i))
        g[v].append((u,i))
    r=1 if len(g[1])>1 else g[1][0][0]
    p=[0]*(n+1)
    pe=[-1]*(n+1)
    ord=[r]
    p[r]=-1
    for u in ord:
        pu=p[u]
        for v,idx in g[u]:
            if v!=pu:
                p[v]=u
                pe[v]=idx
                ord.append(v)
    cnt=[0]*(n+1)
    ans=['R']*(n-1)
    ok=True
    for u in reversed(ord):
        if u==r:
            break
        if len(g[u])==1 or cnt[u]==2:
            pu=p[u]
            cnt[pu]+=1
            if cnt[pu]==1:
                ans[pe[u]]='B'
            elif cnt[pu]>2:
                ok=False
                break
    if ok:
        out.append('YES')
        out.append(''.join(ans))
    else:
        out.append('NO')
print('\n'.join(out))