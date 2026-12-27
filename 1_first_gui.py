import tkinter as tk

root = tk.Tk()
root.title('我的第一个GUI程序')
root.geometry('400x300')
label = tk.Label(root, text='欢迎使用我的第一个GUI程序！', font=('微软雅黑', 14))
label.pack(pady=30)
button = tk.Button(root, text='点击我', width=10)
button.pack()
root.mainloop()
