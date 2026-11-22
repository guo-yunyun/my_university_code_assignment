import random


def generate_number():
    return random.randint(1, 100)


def check_guess(ans, g):
    if g > ans:
        return "猜大了"
    elif g < ans:
        return "猜小了"
    else:
        return "猜对了"


def main():
    print('欢迎来到猜数字游戏，我已经想好了1到100之间的整数数字')
    answer = generate_number()
    attempts = 0
    while True:
        try:
            user_input = input('请输入你要猜的数字：')
            guess = int(user_input)
            attempts += 1
            result = check_guess(answer, guess)
            print(result)
            if result == '猜对了':
                print(f'你用了{attempts}次猜中了答案')
                break
        except ValueError:
            print('输入数字无效，请重新输入一个整数')
            break


if __name__ == '__main__':
    main()
