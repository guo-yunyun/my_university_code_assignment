from book import AddressBook


def input_contact():
    name = input('姓名：').strip()
    phone = input('电话：').strip()
    email = input('邮箱（可空）：').strip()
    addr = input('地址（可空）：').strip()
    return name, phone, email, addr


def menu():
    print("""
===通讯录管理系统===
1.添加联系人
2.查询联系人
3.修改联系人
4.删除联系人
5.显示全部
6.退出
=================
""")


def main():
    book = AddressBook()
    while True:
        menu()
        choice = input('请选择（1-6）：').strip()
        try:
            if choice == '1':
                n, p, e, a = input_contact()
                ok, msg = book.add(n, p, e, a)
                print(msg)
            elif choice == '2':
                kw = input('关键字：').strip()
                res = book.search(kw)
                if res:
                    for c in res:
                        print(c)
                else:
                    print('未找到')
            elif choice == '3':
                name = input('姓名：').strip()
                print('留空则不变')
                p = input('新电话：').strip()
                e = input('新邮箱：').strip()
                a = input('新地址：').strip()
                ok, msg = book.update(name, p, e, a)
                print(msg)
            elif choice == '4':
                name = input('姓名：').strip()
                ok, msg = book.delete(name)
                print(msg)
            elif choice == '5':
                book.show_all()
            elif choice == '6':
                print('已退出')
                break
            else:
                print('请输入1-6')
        except KeyboardInterrupt:
            print('\n已取消')
        except Exception as e:
            print(f'发生错误{e}')


if __name__ == '__main__':
    main()
