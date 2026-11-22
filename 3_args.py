def greet(name, msg='欢迎学习Python'):
    print(f'{name},{msg}')


if __name__ == '__main__':
    print('使用默认参数')
    greet('小明')
    print('使用位置参数')
    greet('小白', '你好呀')
    print('使用关键字参数')
    greet(msg='祝你天天开心', name='小黑')
