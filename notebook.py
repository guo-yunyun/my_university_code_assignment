import tkinter as tk
from tkinter import messagebox

FILENAME = 'note.txt'


def save_file():
    """将文本框内容写入note.txt"""
    content = text.get('1.0', tk.END)
    try:
        with open(FILENAME, 'w', encoding='utf-8') as f:
            f.write(content)
        messagebox.showinfo('提示', '保存成功！')
    except Exception as e:
        messagebox.showerror('错误', f'保存失败{e}')


def open_file():
    """读取note.txt并显示到文本框"""
    text.delete('1.0', tk.END)
    try:
        with open(FILENAME, 'r', encoding='utf-8') as f:
            content = f.read()
        text.insert(tk.END, content)
        messagebox.showinfo('提示', '打开成功！')
    except FileNotFoundError:
        messagebox.showwarning('提示', '文件不存在，请先保存！')
    except Exception as e:
        messagebox.showerror('错误', f'读取失败{e}')


root = tk.Tk()
root.title('简易记事本')
root.geometry('500x400')
# 按钮区
btn_frame = tk.Frame(root)
btn_frame.pack(fill=tk.X, padx=5, pady=5)
tk.Button(btn_frame, text='打开', command=open_file, width=10).pack(side=tk.LEFT, padx=5)
tk.Button(btn_frame, text='保存', command=save_file, width=10).pack(side=tk.LEFT, padx=5)
# 多行文本框
text = tk.Text(root)
text.pack(fill=tk.BOTH, expand=True, padx=5, pady=5)
root.mainloop()
