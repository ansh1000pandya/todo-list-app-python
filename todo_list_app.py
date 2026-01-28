import tkinter as tk
from tkinter import messagebox
window= tk.Tk()
window.title("todo list app")
window.geometry("350x400")
task_entry = tk.Entry(window, width = 25, font=("Arial", 14))
task_entry.pack(pady=10)
task_listbox=tk.Listbox(window, width=30, height=10, font=("Arial", 12))
task_listbox.pack(pady=10)

def add_task():
    task = task_entry.get()
    if task == "":
        messagebox.showwarning("Warning", "Please enter a task")
    else:
        task_listbox.insert(tk.END, task)
        task_entry.delete(0, tk.END)
def delete_task():
    try:
        selected = task_listbox.curselection()[0]
        task_listbox.delete(selected)
    except:
        message.showarning("Warning", "Please select a task to delete!")
def clear_all():
    task_listbox.delete(0, tk.END)
add_button = tk.Button(window, text = "Add Task", width = 15, command = add_task)
add_button.pack(pady=5)

delete_button = tk.Button(window, text = "Delete Task", width = 15, command = delete_task)
delete_button.pack(pady=5)


window.mainloop()
        
