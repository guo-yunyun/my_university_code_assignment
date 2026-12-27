import tkinter as tk


def clear():
    var.set('')


root = tk.Tk()
root.title('事件与变量绑定')
var = tk.StringVar()
var.set('')
entry = tk.Entry(root, textvariable=var, width=30)
entry.pack(pady=10)
label = tk.Label(root, textvariable=var, fg='blue')
label.pack(pady=5)
tk.Button(root, text='清空', command=clear).pack(pady=5)
root.mainloop()
