with open('scores.txt', 'w', encoding='utf-8') as f:
    f.write('小明，85\n小红，92\n小白，78\n小黑，60')
count = 0
total = 0
max_score = -1
max_name = ''
with open('scores.txt', 'r', encoding='utf-8') as f:
    for line in f:
        line = line.strip()
        if not line:
            continue
        name, score = line.split('，')
        score = float(score)
        count += 1
        total += score
        if score > max_score:
            max_score = score
            max_name = name
print(f'人数：{count}')
print(f'平均分：{total / count:.2f}')
print(f'最高分：{max_name}{max_score}')
