#To-Do List App Code (Tkinter + File Handling)

import tkinter as tk
from tkinter import messagebox
import os

# Functions
def add_task():
    task = entry_task.get()
    if task:
        listbox_tasks.insert(tk.END, task)
        entry_task.delete(0, tk.END)
        save_tasks()
    else:
        messagebox.showwarning("Input Error", "Please enter a task.")

def delete_task():
    try:
        selected_index = listbox_tasks.curselection()[0]
        listbox_tasks.delete(selected_index)
        save_tasks()
    except IndexError:
        messagebox.showwarning("Selection Error", "Please select a task to delete.")

def save_tasks():
    tasks = listbox_tasks.get(0, tk.END)
    with open("tasks.txt", "w") as file:
        for task in tasks:
            file.write(task + "\n")

def load_tasks():
    if os.path.exists("tasks.txt"):
        with open("tasks.txt", "r") as file:
            tasks = file.readlines()
        for task in tasks:
            listbox_tasks.insert(tk.END, task.strip())

# Main window
window = tk.Tk()
window.title("To-Do List")
window.geometry("400x400")
window.resizable(False, False)

# Frames
frame_tasks = tk.Frame(window)
frame_tasks.pack(pady=10)

# Listbox and Scrollbar
scrollbar = tk.Scrollbar(frame_tasks)
scrollbar.pack(side=tk.RIGHT, fill=tk.Y)

listbox_tasks = tk.Listbox(frame_tasks, width=40, height=15, yscrollcommand=scrollbar.set)
listbox_tasks.pack(side=tk.LEFT)
scrollbar.config(command=listbox_tasks.yview)

# Entry and Buttons
entry_task = tk.Entry(window, width=40)
entry_task.pack(pady=10)

frame_buttons = tk.Frame(window)
frame_buttons.pack(pady=5)

button_add = tk.Button(frame_buttons, text="Add Task", width=15, command=add_task)
button_add.grid(row=0, column=0, padx=5)

button_delete = tk.Button(frame_buttons, text="Delete Task", width=15, command=delete_task)
button_delete.grid(row=0, column=1, padx=5)

# Load tasks at start
load_tasks()

# Start the app
window.mainloop()