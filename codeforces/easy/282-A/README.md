# Bit++

![Difficulty](https://img.shields.io/badge/Difficulty-Easy-green) ![Rating](https://img.shields.io/badge/Rating-*800-blue) ![Contest](https://img.shields.io/badge/Contest-Codeforces%20Round%20173%20(Div.%202)-orange)

## Problem

A. Bit++
 **time limit per test:** 1 second
 **memory limit per test:** 256 megabytes

The classic programming language of Bitland is Bit++. This language is so peculiar and complicated.

The language is that peculiar as it has exactly one variable, called *x*. Also, there are two operations:

- Operation ++ increases the value of variable *x* by 1.
- Operation -- decreases the value of variable *x* by 1.

A statement in language Bit++ is a sequence, consisting of exactly one operation and one variable *x*. The statement is written without spaces, that is, it can only contain characters "+", "-", "X". Executing a statement means applying the operation it contains.

A programme in Bit++ is a sequence of statements, each of them needs to be executed. Executing a programme means executing all the statements it contains.

You're given a programme in language Bit++. The initial value of *x* is 0. Execute the programme and find its final value (the value of the variable when this programme is executed).

Input

The first line contains a single integer *n* (1 ≤  *n*  ≤ 150) — the number of statements in the programme.

Next *n* lines contain a statement each. Each statement contains exactly one operation (++ or --) and exactly one variable *x* (denoted as letter «X»). Thus, there are no empty statements. The operation and the variable can be written in any order.

Output

Print a single integer — the final value of *x*.

Examples
input
```
1
++X

```
output
```
1

```
input
```
2
X++
--X

```
output
```
0

```

## Solution

**Language:** Python  
**Runtime:** 62 ms  
**Memory:** 20 KB  
**Submitted:** 2026-12-28T17:08:44.977Z  

```py
n = int(input())
x = 0
for _ in range(n):
    s = input().strip()
    if "+" in s:
        x += 1
    else:
        x -= 1
print(x)
```

---

[View on Codeforces](https://codeforces.com/problemset/status?my=on)