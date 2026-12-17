class Student:

    def __init__(self, name, sid, score):
        self.name = name
        self.sid = sid
        self.score = score

    def show(self):
        print('姓名：', self.name, '学号：', self.sid, '成绩：', self.score)

    def get_grade(self):
        if self.score >= 90:
            return '优秀'
        elif self.score >= 80:
            return '良好'
        elif self.score >= 60:
            return '及格'
        else:
            return '不及格'


stu = Student('小白', '1003', 88)
stu.show()
print('该学生的成绩等级是：', stu.get_grade())
