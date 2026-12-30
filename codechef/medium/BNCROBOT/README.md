# BNCROBOT

![Difficulty](https://img.shields.io/badge/Difficulty-Medium-yellow)

## Problem

### Bouncing Robot

A robot moves along a corridor of $W + 1$ cells, numbered $0, 1, \ldots, W$ from left to right. It executes a program $S$: a string of $N$ commands, each of which is `L` or `R`.

- On `L`, the robot moves one cell to the left. If it is in cell $0$, it bounces off the wall and moves to cell $1$ instead.
- On `R`, the robot moves one cell to the right. If it is in cell $W$, it bounces off the wall and moves to cell $W - 1$ instead.

Nobody remembers in which cell the robot started. Answer $Q$ questions. In the $i$-th question, the robot was seen in cell $Y_i$ right after executing the first $K_i$ commands of $S$; count the cells $x$ ($0 \leq x \leq W$) such that a robot starting in cell $x$ is in cell $Y_i$ after executing the first $K_i$ commands.

### Input Format
- The first line of input will contain a single integer $T$, denoting the number of test cases.
- Each test case consists of multiple lines of input.
- The first line of each test case contains three space-separated integers $N$, $W$ and $Q$ — the length of the program, the number of the rightmost cell and the number of questions.
- The second line contains the program $S$, a string of $N$ characters, each `L` or `R`.
- The $i$-th of the next $Q$ lines contains two space-separated integers $K_i$ and $Y_i$ — the $i$-th question.
### Output Format

For each question, output on a new line a single integer — the number of cells $x$ ($0 \leq x \leq W$) such that a robot starting in cell $x$ is in cell $Y_i$ after executing the first $K_i$ commands of $S$.

### Constraints
- $1 \leq T \leq 10^4$
- $1 \leq N \leq 2 \cdot 10^5$
- $1 \leq W \leq 10^9$
- $1 \leq Q \leq 2 \cdot 10^5$
- $S$ consists only of the characters `L` and `R`.
- $0 \leq K_i \leq N$
- $0 \leq Y_i \leq W$
- The sum of $N$ over all test cases does not exceed $2 \cdot 10^5$.
- The sum of $Q$ over all test cases does not exceed $2 \cdot 10^5$.
### Sample 1:
Input
Output
```
2
8 6 7
LLRRRRRR
0 3
2 0
6 5
6 6
4 4
7 4
8 6
2 1000000000 3
LR
2 2
2 1
1 1000000000

```
```
1
2
3
2
1
0
4
2
1
0

```
### Explanation:

 **Test case 1:** The program is `LLRRRRRR` and the corridor has cells $0$ to $6$.

- After $0$ commands, only a robot that started in cell $3$ is in cell $3$.
- After `LL`, a robot is in cell $0$ if it started in cell $0$ or $2$: for example, $2 \to 1 \to 0$ and $0 \to 1 \to 0$.
- After `LLRRRR`, a robot is in cell $5$ if it started in cell $1$, $3$ or $5$, and in cell $6$ if it started in cell $4$ or $6$.
- After `LLRR`, a robot is in cell $4$ only if it started in cell $4$.
- After `LLRRRRR`, no robot is in cell $4$.
- After all $8$ commands, a robot is in cell $6$ if it started in cell $0$, $2$, $4$ or $6$. For example, $0 \to 1 \to 0 \to 1 \to 2 \to 3 \to 4 \to 5 \to 6$.

 **Test case 2:** After `LR`, a robot is in cell $2$ if it started in cell $0$ or $2$, and in cell $1$ if it started in cell $1$. After `L`, no robot is in cell $10^9$.

## Solution

**Language:** Python  
**Runtime:** 0.92 s  
**Memory:** N/A  
**Submitted:** 2026-12-30T16:17:05.958Z  

```py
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
```

---

[View on CodeChef](https://www.codechef.com/problems/BNCROBOT)