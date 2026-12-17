lines = [
    '宝剑锋从磨砺出\n',
    '梅花香自苦寒来\n',
    '书山有路勤为径\n',
    '学海无崖苦作舟\n',
    '千里之行，始于足下\n'
]
with open('poem.txt', 'w', encoding='utf-8') as f:
    for line in lines:
        f.write(line)
print('read()方式')
with open('poem.txt', 'r', encoding='utf-8') as f:
    print(f.read())
print('readlines()方式')
with open('poem.txt', 'r', encoding='utf-8') as f:
    lst = f.readlines()
    for line in lst:
        print(line, end=' ')
print('\nfor循环')
with open('poem.txt', 'r', encoding='utf-8') as f:
    for line in f:
        print(line, end=' ')
