import csv
import os

FILE = "scores.csv"


def load_data():
    data = []
    if not os.path.exists(FILE) or os.path.getsize(FILE) == 0:
        return data
    with open(FILE, "r", encoding="utf-8-sig") as f:
        reader = csv.DictReader(f)
        for row in reader:
            row["成绩"] = float(row["成绩"])
            data.append(row)
    return data


def save_one(name, score):
    need_header = (not os.path.exists(FILE)) or os.path.getsize(FILE) == 0
    encoding = "utf-8-sig" if need_header else "utf-8"
    with open(FILE, "a", newline="", encoding=encoding) as f:
        writer = csv.DictWriter(f, fieldnames=["姓名", "成绩"])
        if need_header:
            writer.writeheader()
        writer.writerow({"姓名": name, "成绩": score})


def input_score():
    while True:
        name = input("请输入姓名（回车结束）：").strip()
        if not name:
            break
        while True:
            raw = input("请输入成绩：").strip()
            try:
                score = float(raw)
            except ValueError:
                print("成绩必须是数字，请重新输入")
                continue
            if not (0 <= score <= 100):
                print("成绩应在 0~100 之间，请重新输入")
                continue
            break
        save_one(name, score)
        print(f"{name} 的成绩已保存")


def query_score():
    name = input("请输入要查询的姓名：").strip()
    data = load_data()
    found = [s for s in data if s["姓名"] == name]
    if not found:
        print("未找到该学生")
        return
    for s in found:
        print(f"{s['姓名']} : {s['成绩']}")


def stat_score():
    data = load_data()
    if not data:
        print("暂无数据")
        return
    total = sum(s["成绩"] for s in data)
    avg = total / len(data)
    pass_num = sum(1 for s in data if s["成绩"] >= 60)
    rate = pass_num / len(data) * 100
    print(f"人数：{len(data)}")
    print(f"平均分：{avg:.2f}")
    print(f"及格率：{rate:.2f}%")
    print(f"最高分：{max(s['成绩'] for s in data)}")


def menu():
    while True:
        print("\n===== 学生成绩管理系统 =====")
        print("1. 录入成绩")
        print("2. 查询成绩")
        print("3. 统计平均分与及格率")
        print("4. 退出")
        choice = input("请选择：").strip()
        if choice == "1":
            input_score()
        elif choice == "2":
            query_score()
        elif choice == "3":
            stat_score()
        elif choice == "4":
            print("已退出")
            break
        else:
            print("无效选择")


if __name__ == "__main__":
    menu()