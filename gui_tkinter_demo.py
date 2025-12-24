import tkinter as tk
from tkinter import ttk, messagebox

root = tk.Tk()
root.title("GUI Development in Python - Tkinter")
root.geometry("900x700")
root.iconbitmap("bhargavi.ico")  

def on_button_click():
    messagebox.showinfo("Event Triggered", "Button Clicked")

def exit_app():
    root.quit()

# Menu Bar
menu_bar = tk.Menu(root)

file_menu = tk.Menu(menu_bar, tearoff=0)
file_menu.add_command(label="Exit", command=exit_app)
menu_bar.add_cascade(label="File", menu=file_menu)

help_menu = tk.Menu(menu_bar, tearoff=0)
help_menu.add_command(
    label="About",
    command=lambda: messagebox.showinfo("About", "Tkinter GUI application")
)
menu_bar.add_cascade(label="Help", menu=help_menu)
root.config(menu=menu_bar)

# Toolbar
toolbar = tk.Frame(root, bg="lightgray", relief=tk.RAISED, bd=2)
btn_toolbar = tk.Button(toolbar, text="Click Me", command=on_button_click)
btn_toolbar.pack(side=tk.LEFT, padx=2)
toolbar.pack(side=tk.TOP, fill=tk.X)

# Status Bar
status_var = tk.StringVar(value="Ready")
status_bar = tk.Label(root, textvariable=status_var, bd=1, relief=tk.SUNKEN, anchor=tk.W)
status_bar.pack(side=tk.BOTTOM, fill=tk.X)

# Main Frame
main_frame = tk.Frame(root)
main_frame.pack(pady=10)

tk.Label(main_frame, text="Enter Your Name:").grid(row=0, column=0, padx=5, pady=5)
tk.Entry(main_frame).grid(row=0, column=1, padx=5, pady=5)
tk.Button(main_frame, text="Submit", command=on_button_click).grid(row=0, column=2, padx=5, pady=5)

# Widgets
tk.Scale(root, from_=0, to=100, orient=tk.HORIZONTAL, label="Volume").pack(pady=10)
tk.Spinbox(root, from_=1, to=10).pack(pady=10)

listbox = tk.Listbox(root, height=4)
listbox.insert(tk.END, "Python")
listbox.insert(tk.END, "Java")
listbox.insert(tk.END, "C++")
listbox.pack(pady=10)

combo = ttk.Combobox(root, values=["India", "USA", "UK", "Canada"])
combo.current(0)
combo.pack(pady=10)

# Treeview
columns = ("ID", "Name", "Course")
tree = ttk.Treeview(root, columns=columns, show="headings")
for col in columns:
    tree.heading(col, text=col)

tree.insert("", tk.END, values=(1, "Bhargavi", "Python"))
tree.insert("", tk.END, values=(2, "Alex", "Java"))
tree.pack(pady=10)

# Canvas
canvas = tk.Canvas(root, width=300, height=200, bg="white")
canvas.create_line(10, 10, 200, 10, fill="blue", width=2)
canvas.create_rectangle(50, 50, 150, 120, outline="red", width=2)
canvas.pack(pady=10)

root.mainloop()



