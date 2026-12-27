import tkinter as tk
from tkinter import messagebox


def calculate():
    try:
        a = float(entry1.get())
        b = float(entry2.get())
        result_label.config(text=f'结果：{a + b}')
    except ValueError:
        messagebox.showerror('错误', '请输入有效数字！')


root = tk.Tk()
root.title('加法计算器')
root.geometry('300x200')
tk.Label(root, text='第一个数：').pack()
entry1 = tk.Entry(root)
entry1.pack()
tk.Label(root, text='第二个数：').pack()
entry2 = tk.Entry(root)
entry2.pack()
tk.Button(root, text='计算', command=calculate).pack(pady=5)
result_label = tk.Label(root, text='结果：')
result_label.pack()
root.mainloop()
