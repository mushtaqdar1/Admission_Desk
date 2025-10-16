<<<<<<< HEAD
import tkinter as tk
from tkinter import messagebox, filedialog
from PIL import Image, ImageTk

from db import init_db, save_admission, update_admission, admission_exists
from auth import authenticate
from utils import validate_email, validate_phone
from export import export_to_pdf
# from dashboard.viewer import dashboard  # Uncomment when dashboard module is ready

init_db()

def login_screen():
    def try_login():
        if authenticate(user_var.get(), pass_var.get()):
            login.destroy()
            admission_form()
        else:
            messagebox.showerror("Login Failed", "Invalid credentials.")

    login = tk.Tk()
    login.title("KCET Admin Login")
    tk.Label(login, text="Username").pack()
    user_var = tk.StringVar()
    tk.Entry(login, textvariable=user_var).pack()
    tk.Label(login, text="Password").pack()
    pass_var = tk.StringVar()
    tk.Entry(login, textvariable=pass_var, show="*").pack()
    tk.Button(login, text="Login", command=try_login).pack(pady=10)
    login.mainloop()

def admission_form():
    def submit():
        data = {
            "name": name.get(), "dob": dob.get(), "gender": gender.get(),
            "course": course.get(), "email": email.get(),
            "phone": phone.get(), "address": address.get(),
            "photo": photo_path.get()
        }
        if not all(data.values()):
            messagebox.showerror("Error", "All fields including photo are required.")
            return
        if not validate_email(data["email"]):
            messagebox.showerror("Error", "Invalid email.")
            return
        if not validate_phone(data["phone"]):
            messagebox.showerror("Error", "Invalid phone.")
            return
        if admission_exists(data["email"], data["phone"]):
            messagebox.showerror("Duplicate", "Admission already exists for this email or phone.")
            return
        save_admission(data)
        export_to_pdf(data)
        messagebox.showinfo("Success", "Admission saved and exported.")
        clear_fields()

    def update():
        data = {
            "name": name.get(), "dob": dob.get(), "gender": gender.get(),
            "course": course.get(), "email": email.get(),
            "phone": phone.get(), "address": address.get(),
            "photo": photo_path.get()
        }
        if not all(data.values()):
            messagebox.showerror("Error", "All fields including photo are required.")
            return
        update_admission(data)
        messagebox.showinfo("Updated", "Admission record updated.")
        clear_fields()

    def upload_photo():
        path = filedialog.askopenfilename(filetypes=[("Image Files", "*.jpg *.png *.jpeg")])
        if path:
            photo_path.set(path)
            show_photo_preview(path)

    def show_photo_preview(path):
        nonlocal photo_preview, photo_label
        try:
            img = Image.open(path)
            img.thumbnail((150, 150))
            photo_preview = ImageTk.PhotoImage(img)
            if photo_label:
                photo_label.config(image=photo_preview)
            else:
                photo_label = tk.Label(app, image=photo_preview)
                photo_label.pack(pady=5)
        except Exception as e:
            messagebox.showerror("Error", f"Could not load image: {e}")

    def clear_fields():
        for var in [name, dob, gender, course, email, phone, address, photo_path]:
            var.set("")
        if photo_label:
            photo_label.config(image="")

    app = tk.Tk()
    app.title("KCET Admission Desk – Kashmir Edition")
    app.geometry("500x700")

    tk.Label(app, text="KCET Kashmir Admission Form", font=("Arial", 16)).pack(pady=10)

    name, dob, gender, course, email, phone, address, photo_path = [tk.StringVar() for _ in range(8)]
    fields = [("Full Name", name), ("DOB", dob), ("Gender", gender),
              ("Course", course), ("Email", email), ("Phone", phone), ("Address", address)]

    for label, var in fields:
        tk.Label(app, text=label).pack()
        tk.Entry(app, textvariable=var, width=50).pack(pady=5)

    tk.Label(app, text="Student Photo").pack()
    tk.Entry(app, textvariable=photo_path, width=50).pack(pady=5)
    tk.Button(app, text="Upload Photo", command=upload_photo).pack(pady=5)

    photo_preview = None
    photo_label = None

    tk.Button(app, text="Submit", command=submit).pack(pady=10)
    tk.Button(app, text="Update", command=update).pack(pady=5)

    app.mainloop()

=======
import tkinter as tk
from tkinter import messagebox, filedialog
from PIL import Image, ImageTk

from db import init_db, save_admission, update_admission, admission_exists
from auth import authenticate
from utils import validate_email, validate_phone
from export import export_to_pdf
# from dashboard.viewer import dashboard  # Uncomment when dashboard module is ready

init_db()

def login_screen():
    def try_login():
        if authenticate(user_var.get(), pass_var.get()):
            login.destroy()
            admission_form()
        else:
            messagebox.showerror("Login Failed", "Invalid credentials.")

    login = tk.Tk()
    login.title("KCET Admin Login")
    tk.Label(login, text="Username").pack()
    user_var = tk.StringVar()
    tk.Entry(login, textvariable=user_var).pack()
    tk.Label(login, text="Password").pack()
    pass_var = tk.StringVar()
    tk.Entry(login, textvariable=pass_var, show="*").pack()
    tk.Button(login, text="Login", command=try_login).pack(pady=10)
    login.mainloop()

def admission_form():
    def submit():
        data = {
            "name": name.get(), "dob": dob.get(), "gender": gender.get(),
            "course": course.get(), "email": email.get(),
            "phone": phone.get(), "address": address.get(),
            "photo": photo_path.get()
        }
        if not all(data.values()):
            messagebox.showerror("Error", "All fields including photo are required.")
            return
        if not validate_email(data["email"]):
            messagebox.showerror("Error", "Invalid email.")
            return
        if not validate_phone(data["phone"]):
            messagebox.showerror("Error", "Invalid phone.")
            return
        if admission_exists(data["email"], data["phone"]):
            messagebox.showerror("Duplicate", "Admission already exists for this email or phone.")
            return
        save_admission(data)
        export_to_pdf(data)
        messagebox.showinfo("Success", "Admission saved and exported.")
        clear_fields()

    def update():
        data = {
            "name": name.get(), "dob": dob.get(), "gender": gender.get(),
            "course": course.get(), "email": email.get(),
            "phone": phone.get(), "address": address.get(),
            "photo": photo_path.get()
        }
        if not all(data.values()):
            messagebox.showerror("Error", "All fields including photo are required.")
            return
        update_admission(data)
        messagebox.showinfo("Updated", "Admission record updated.")
        clear_fields()

    def upload_photo():
        path = filedialog.askopenfilename(filetypes=[("Image Files", "*.jpg *.png *.jpeg")])
        if path:
            photo_path.set(path)
            show_photo_preview(path)

    def show_photo_preview(path):
        nonlocal photo_preview, photo_label
        try:
            img = Image.open(path)
            img.thumbnail((150, 150))
            photo_preview = ImageTk.PhotoImage(img)
            if photo_label:
                photo_label.config(image=photo_preview)
            else:
                photo_label = tk.Label(app, image=photo_preview)
                photo_label.pack(pady=5)
        except Exception as e:
            messagebox.showerror("Error", f"Could not load image: {e}")

    def clear_fields():
        for var in [name, dob, gender, course, email, phone, address, photo_path]:
            var.set("")
        if photo_label:
            photo_label.config(image="")

    app = tk.Tk()
    app.title("KCET Admission Desk – Kashmir Edition")
    app.geometry("500x700")

    tk.Label(app, text="KCET Kashmir Admission Form", font=("Arial", 16)).pack(pady=10)

    name, dob, gender, course, email, phone, address, photo_path = [tk.StringVar() for _ in range(8)]
    fields = [("Full Name", name), ("DOB", dob), ("Gender", gender),
              ("Course", course), ("Email", email), ("Phone", phone), ("Address", address)]

    for label, var in fields:
        tk.Label(app, text=label).pack()
        tk.Entry(app, textvariable=var, width=50).pack(pady=5)

    tk.Label(app, text="Student Photo").pack()
    tk.Entry(app, textvariable=photo_path, width=50).pack(pady=5)
    tk.Button(app, text="Upload Photo", command=upload_photo).pack(pady=5)

    photo_preview = None
    photo_label = None

    tk.Button(app, text="Submit", command=submit).pack(pady=10)
    tk.Button(app, text="Update", command=update).pack(pady=5)

    app.mainloop()

>>>>>>> e2214972d111e97a1dcd46a0e1c2e53a5ae707b5
login_screen()