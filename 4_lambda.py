if __name__ == '__main__':
    students = [('小明', 85), ('小白', 95), ('小黑', 78)]
    sorted_by_score = sorted(students, key=lambda x: x[1], reverse=True)
    print('成绩降序：', sorted_by_score)
    sorted_by_score = sorted(students, key=lambda x: x[0])
    print('成绩升序：', sorted_by_score)
