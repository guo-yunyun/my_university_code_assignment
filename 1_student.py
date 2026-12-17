class Student:
    def __init__(self, name, sid, score):
        self.name = name
        self.sid = sid
        self.score = score

    def show(self):
        print('姓名：', self.name, '学号：', self.sid, '成绩：', self.score)


stu1 = Student('小明', '1001', 85)
stu2 = Student('小红', '1002', 92)
stu1.show()
stu2.show()
