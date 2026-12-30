# EXTRSUMS

![Difficulty](https://img.shields.io/badge/Difficulty-Medium-yellow)

## Problem

### Extreme Sums

You are given an array $A_1, A_2, \ldots, A_N$.

Find any permutation $P_1, P_2, \ldots, P_N$ of $1, 2, \ldots, N$ such that for every $i$ ($1 \leq i \leq N$),

$$
A_i = P_i + \max_{1 \leq j \leq i} P_j + \min_{i \leq j \leq N} P_j,
$$

or report that no such permutation exists.

Here, $P_1, P_2, \ldots, P_N$ is a permutation of the integers from $1$ to $N$ if $1 \leq P_i \leq N$ for all $1 \leq i \leq N$, and all $P_i$ are distinct.

### Input Format
- The first line of input will contain a single integer $T$, denoting the number of test cases.
- Each test case consists of two lines of input.
- The first line of each test case contains a single integer $N$ — the length of the array.
- The second line contains $N$ space-separated integers $A_1, A_2, \ldots, A_N$ — the elements of the array.
### Output Format

For each test case, output `-1` on a new line if no such permutation exists. Otherwise, output on a new line $N$ space-separated integers $P_1, P_2, \ldots, P_N$ — a suitable permutation.

If there are multiple valid permutations, you may print any of them.

### Constraints
- $1 \leq T \leq 10^5$
- $1 \leq N \leq 3 \cdot 10^5$
- $1 \leq A_i \leq 3 \cdot N$
- The sum of $N$ over all test cases does not exceed $3 \cdot 10^5$.
### Sample 1:
Input
Output
```
3
5
5 4 11 13 11
3
3 6 9
4
5 7 6 10

```
```
2 1 4 5 3
1 2 3
-1

```
### Explanation:

 **Test case 1:** For $P = [2, 1, 4, 5, 3]$, the prefix maxima are $[2, 2, 4, 5, 5]$ and the suffix minima are $[1, 1, 3, 3, 3]$, so the sums are $[5, 4, 11, 13, 11]$.

 **Test case 2:** The permutation $P = [1, 2, 3]$ works.

 **Test case 3:** It can be shown that no valid permutation exists.

## Solution

**Language:** Python  
**Runtime:** 0.46 s  
**Memory:** N/A  
**Submitted:** 2026-12-30T16:13:15.742Z  

```py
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
```

---

[View on CodeChef](https://www.codechef.com/problems/EXTRSUMS)