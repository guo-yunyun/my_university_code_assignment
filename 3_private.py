class Student:
    def __init__(self,name,sid,score):
        self.name=name
        self.sid=sid
        self.__score=score
    def show(self):
        print('姓名：',self.name,'学号：',self.sid,'成绩：',self.__score)
    def get_score(self):
        return self.__score
    def set_score(self,s):
        self.__score=s
stu=Student('小黑','100',78)
print('正常读取成绩：',stu.get_score())
stu.set_score(88)
print('修改后的成绩：',stu.get_score())
print('尝试直接访问私有属性')
try:
    print(stu.__score)
except Exception as e:
    print('报错啦，报错内容为：',e)