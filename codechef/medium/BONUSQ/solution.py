t = int(input())
for i in range(t):
    n,m,k=map(int,input().split())
    answers=[]
    for j in range(n):
        row = input().strip()
        answers.append(row)
    base_scores = []
    for row in answers:
        ones_count = row.count("1")
        base_scores.append(ones_count)
    max_passing = 0
    for j in range(m):
        passing = 0
        for i in range(n):
            score = base_scores[i]
            if answers[i][j] == "0":
                score = score + 1
            if score >= k:
                passing = passing + 1
        if passing > max_passing:
            max_passing = passing
    print(max_passing)
    
