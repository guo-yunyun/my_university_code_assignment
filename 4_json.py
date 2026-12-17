import json

students = [
    {'id': '1001', 'name': '小明', 'age': 18, 'major': '语文'},
    {'id': '1002', 'name': '小红', 'age': 19, 'major': '数学'},
    {'id': '1003', 'name': '小白', 'age': 20, 'major': '英语'}
]
with open('students.json', 'w', encoding='utf-8') as f:
    json.dump(students, f, ensure_ascii=False, indent=4)
with open('students.json', 'r', encoding='utf-8') as f:
    data = json.load(f)
sid = input('请输入要查寻的学生号：')
for s in data:
    if s['id'] == sid:
        print('查询的结果为：', s)
        break
    else:
        print('未找到该学生')
