import csv
import tkinter as tk
from tkinter import ttk, messagebox
import sqlite3
from export import export_to_pdf
from dashboard.roles import get_role


def load_data(tree, filter_text=""):
    conn = sqlite3.connect("data/admissions.db")
    c = conn.cursor()
    query = "SELECT name, dob, gender, course, email, phone, address FROM admissions"
    if filter_text:
        query += f" WHERE name LIKE '%{filter_text}%' OR course LIKE '%{filter_text}%' OR phone LIKE '%{filter_text}%'"
    c.execute(query)
    rows = c.fetchall()
    tree.delete(*tree.get_children())
    for row in rows:
        tree.insert("", "end", values=row)
    conn.close()

def dashboard(username):
    role = get_role(username)
    root = tk.Tk()
    root.title(f"KCET Dashboard – {role.capitalize()}")
    if role == "admin":
        tk.Button(root, text="Export All to CSV", command=lambda: export_to_csv(tree)).pack(pady=5)

    tk.Label(root, text="Search Admissions").pack()
    search_var = tk.StringVar()
    tk.Entry(root, textvariable=search_var).pack()

    tree = ttk.Treeview(root, columns=("Name", "DOB", "Gender", "Course", "Email", "Phone", "Address"), show="headings")
    for col in tree["columns"]:
        tree.heading(col, text=col)
    tree.pack(expand=True, fill="both")

    def refresh():
        load_data(tree, search_var.get())

    tk.Button(root, text="Search", command=refresh).pack()

    if role == "admin":
        def export_selected():
            selected = tree.item(tree.selection())["values"]
            if selected:
                data = dict(zip(tree["columns"], selected))
                export_to_pdf(data)
        tk.Button(root, text="Export Selected to PDF", command=export_selected).pack()

    load_data(tree)
    root.mainloop()

def export_to_csv(tree):
    if not tree.get_children():
        messagebox.showinfo("No Data", "No records to export.")
        return
    with open("filtered_admissions.csv", "w", newline='') as f:
        writer = csv.writer(f)
        writer.writerow(tree["columns"])
        for row_id in tree.get_children():
            row = tree.item(row_id)["values"]
            writer.writerow(row)
    messagebox.showinfo("Exported", "Data saved to filtered_admissions.csv")