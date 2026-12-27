import json
import os

DATA_FILE = 'data.json'


class Contact:
    def __init__(self, name, phone, email='', address=''):
        self.name = name
        self.phone = phone
        self.email = email
        self.address = address

    def to_dict(self):
        return {'name': self.name, 'phone': self.phone, 'email': self.email, 'address': self.address}

    @staticmethod
    def from_dict(d):
        return Contact(
            d.get('name', ''),
            d.get('phone', ''),
            d.get('email', ''),
            d.get('address', '')
        )

    def __str__(self):
        return (f'姓名：{self.name}|电话：{self.phone}'
                f'|邮箱：{self.email}|地址：{self.address}')


class AddressBook:
    """通讯录管理类"""

    def __init__(self):
        self.contacts = []
        self.load()

    def load(self):
        if not os.path.exists(DATA_FILE):
            return
        try:
            with open(DATA_FILE, 'r', encoding='utf-8') as f:
                data = json.load(f)
                self.contacts = [Contact.from_dict(i) for i in data]
        except Exception:
            print('数据读取失败，已重置')

    def save(self):
        with open(DATA_FILE, 'w', encoding='utf-8') as f:
            json.dump([c.to_dict() for c in self.contacts], f, ensure_ascii=False, indent=2, )

    def add(self, name, phone, email, address):
        if not name or not phone:
            return False, '姓名和电话不能为空'
        c = Contact(name, phone, email, address)
        self.contacts.append(c)
        self.save()
        return True, '添加成功'

    def search(self, keyword):
        keyword = keyword.lower()
        result = []
        for c in self.contacts:
            if keyword in c.name.lower():
                result.append(c)
            elif keyword in c.phone:
                result.append(c)
        return result

    def update(self, name, phone, email, address):
        for c in self.contacts:
            if c.name != name:
                continue
            if phone:
                c.phone = phone
            if email:
                c.email = email
            if address:
                c.address = address
            self.save()
            return True, '修改成功'
        return False, '未找到该联系人'

    def delete(self, name):
        for c in self.contacts:
            if c.name == name:
                self.contacts.remove(c)
                self.save()
                return True, '删除成功'
        return False, '未找到该联系人'

    def show_all(self):
        if not self.contacts:
            print('通讯录为空')
            return
        for i, c in enumerate(self.contacts, 1):
            print(f'{i}.{c}')
