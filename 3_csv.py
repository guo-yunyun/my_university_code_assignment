import csv

students = [
    ['姓名', '成绩'],
    ['小明', '85'],
    ['小红', '92'],
    ['小白', '78'],
    ['小黑', '88']
]
with open('students.csv', 'w', newline='', encoding='utf-8-sig') as f:
    writer = csv.writer(f)
    writer.writerows(students)
with open('students.csv', 'r', encoding='utf-8-sig') as f:
    reader = csv.DictReader(f)
    data = list(reader)
data.sort(key=lambda x: float(x['成绩']), reverse=True)
print('成绩从高到低：')
for s in data:
    print(f'{s['姓名']}：{s['成绩']}')

