t = int(input())

for _ in range(t):
  n = int(input())
  a = list(map(int, input().split()))

  cnt = [0] * (n + 1)
  for vote in a:
    cnt[vote] += 1

  best = -1
  best_count = 0
  second_best = -1

  for x in range(1, n + 1):
    c = cnt[x]
    if c > best:
      second_best = best
      best = c
      best_count = 1
    elif c == best:
      best_count += 1
    elif c > second_best:
      second_best = c

  ans = 0
  for i in range(1, n + 1):
    target = a[i - 1]
    new_target_cnt = cnt[target] - 1

    if cnt[i] == best and best_count == 1:
      max_other = max(second_best, new_target_cnt)
    elif cnt[i] == best and best_count == 2 and cnt[target] == best:
      max_other = max(second_best, best - 1)
    else:
      max_other = best

    if cnt[i] > max_other:
      ans += 1

  print(ans)