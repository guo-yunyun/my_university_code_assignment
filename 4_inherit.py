class Student:
    def __init__(self, name, sid, score):
        self.name = name
        self.sid = sid
        self.score = score

    def show(self):
        print('姓名', self.name, '学号', self.sid, '成绩', self.score)


class GraduateStudent(Student):
    def __init__(self, name, sid, score, tutor):
        super().__init__(name, sid, score)
        self.tutor = tutor

    def show(self):
        print('研究生信息')
        print('姓名：', self.name, '学号：', self.sid, '成绩：', self.score, '导师：', self.tutor)


grad_stu = GraduateStudent('小明', '1001', 90, '李教授')
grad_stu.show()
