# TWOTONE

![Difficulty](https://img.shields.io/badge/Difficulty-Medium-yellow)

## Problem

### Two-Tone Tree

You are given a tree with $N$ vertices, numbered from $1$ to $N$. A *leaf* is a vertex with exactly one incident edge.

Color every edge either red or blue such that the simple path between any two distinct leaves contains at least one edge of each color.

Determine whether this is possible and, if so, output any valid coloring.

### Input Format
- The first line of input will contain a single integer $T$, denoting the number of test cases.
- Each test case consists of multiple lines of input.
- The first line of each test case contains a single integer $N$ — the number of vertices of the tree.
- Each of the next $N - 1$ lines contains two space-separated integers $U$ and $V$ — the endpoints of an edge. It is guaranteed that the edges form a tree.
### Output Format

For each test case, if there is no valid coloring, output on a new line `NO`.

Otherwise, output `YES` on a new line, followed by a string of $N - 1$ characters on the next line, where the $i$-th character is `R` if the $i$-th edge of the input is red, and `B` if it is blue. If there are multiple valid colorings, you may print any of them.

Each letter of `YES` and `NO` may be printed in either uppercase or lowercase. The coloring string must use uppercase `R` and `B`.

### Constraints
- $1 \leq T \leq 10^4$
- $3 \leq N \leq 2 \cdot 10^5$
- $1 \leq U, V \leq N$
- The given edges form a tree.
- The sum of $N$ over all test cases does not exceed $2 \cdot 10^5$.
### Sample 1:
Input
Output
```
3
8
3 1
5 2
3 5
6 4
7 5
3 6
4 8
10
7 2
1 2
4 3
7 4
2 10
9 5
8 4
9 7
6 9
5
4 2
2 5
2 1
1 3

```
```
YES
RRBBBRB
NO
YES
BRBR

```
### Explanation:

 **Test case 1:** The leaves are vertices $1, 2, 7, 8$. For example, the path between leaves $1$ and $8$ goes through vertices $1, 3, 6, 4, 8$, and its edges are red, red, blue, blue.

 **Test case 2:** It can be shown that no valid coloring exists.

 **Test case 3:** The leaves are vertices $3, 4, 5$. The path between leaves $4$ and $5$ has one blue edge and one red edge.

## Solution

**Language:** Python  
**Runtime:** 1.16 s  
**Memory:** N/A  
**Submitted:** 2026-12-30T16:21:50.993Z  

```py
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
```

---

[View on CodeChef](https://www.codechef.com/problems/TWOTONE)