t=int(input())
for i in range(t):
    n,x=map(int,input().split())
    costs=list(map(int,input().split()))

    extra=x-sum(costs)
    count=costs.count(extra)

    if count==1:
        print("YES")
    else:
        print("NO")

