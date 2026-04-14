import tkinter as tk

# ============================
# بيانات المستخدمين
# ============================
users = {
    "admin": {"password": "123", "role": "admin"},
    "tebo": {"password": "0000", "role": "user"},
    "student1": {"password": "1111", "role": "user"},
}

# ============================
# نافذة رئيسية
# ============================
window = tk.Tk()
window.title("User Management System")
window.geometry("500x400")

# ============================
# Frames (الصفحات)
# ============================
login_frame = tk.Frame(window)
loading_frame = tk.Frame(window)
admin_frame = tk.Frame(window)
create_frame = tk.Frame(window)
delete_frame = tk.Frame(window)
change_pass_frame = tk.Frame(window)
change_role_frame = tk.Frame(window)

frames = (login_frame, loading_frame, admin_frame,
          create_frame, delete_frame, change_pass_frame, change_role_frame)

for f in frames:
    f.grid(row=0, column=0, sticky="nsew")

def show_frame(frame):
    frame.tkraise()

# ============================
# أدوات مشتركة
# ============================
def refresh_user_list():
    user_listbox.delete(0, tk.END)
    for name, data in users.items():
        user_listbox.insert(tk.END, f"{name}  |  {data['role']}")

# ============================
# شاشة التحميل
# ============================
loading_label = tk.Label(loading_frame, text="Loading...", font=("Arial", 16))
loading_label.pack(pady=40)

def animate_loading():
    text = loading_label.cget("text")
    if text.endswith("..."):
        loading_label.config(text=text[:-3])
    else:
        loading_label.config(text=text + ".")
    loading_frame.after(300, animate_loading)

def start_loading(next_frame, message):
    loading_label.config(text=message)
    show_frame(loading_frame)
    animate_loading()
    window.after(2000, lambda: show_frame(next_frame))

# ============================
# صفحة Login
# ============================
tk.Label(login_frame, text="Login", font=("Arial", 18)).pack(pady=10)

tk.Label(login_frame, text="Username").pack()
username_entry = tk.Entry(login_frame)
username_entry.pack()

tk.Label(login_frame, text="Password").pack()
password_entry = tk.Entry(login_frame, show="*")
password_entry.pack()

error_label = tk.Label(login_frame, text="", fg="red")
error_label.pack(pady=5)

def login():
    user = username_entry.get()
    pwd = password_entry.get()

    if user in users:
        if users[user]["password"] == pwd:
            error_label.config(text="")
            if users[user]["role"] == "admin":
                refresh_user_list()
                start_loading(admin_frame, "Préparation du système")
            else:
                start_loading(login_frame, "Bienvenue")
        else:
            error_label.config(text="Error: Wrong password")
    else:
        error_label.config(text="Error: Username not found")

tk.Button(login_frame, text="Login", command=login).pack(pady=5)

# ============================
# صفحة Admin Panel
# ============================
tk.Label(admin_frame, text="Admin Panel", font=("Arial", 18)).pack(pady=10)

# قائمة المستخدمين
user_listbox = tk.Listbox(admin_frame, width=40, height=10)
user_listbox.pack(pady=5)

def get_selected_user():
    try:
        selection = user_listbox.get(user_listbox.curselection())
        username = selection.split("|")[0].strip()
        return username
    except:
        return None

admin_msg = tk.Label(admin_frame, text="", fg="red")
admin_msg.pack()

btn_frame = tk.Frame(admin_frame)
btn_frame.pack(pady=10)

tk.Button(btn_frame, text="Add User",
          command=lambda: show_frame(create_frame)).grid(row=0, column=0, padx=5)
tk.Button(btn_frame, text="Delete User",
          command=lambda: show_frame(delete_frame)).grid(row=0, column=1, padx=5)
tk.Button(btn_frame, text="Change Password",
          command=lambda: show_frame(change_pass_frame)).grid(row=0, column=2, padx=5)
tk.Button(btn_frame, text="Change Role",
          command=lambda: show_frame(change_role_frame)).grid(row=0, column=3, padx=5)

tk.Button(admin_frame, text="Back to Login",
          command=lambda: show_frame(login_frame)).pack(pady=5)

# ============================
# صفحة Create User
# ============================
tk.Label(create_frame, text="Create New User", font=("Arial", 16)).pack(pady=10)

tk.Label(create_frame, text="Username").pack()
new_user_entry = tk.Entry(create_frame)
new_user_entry.pack()

tk.Label(create_frame, text="Password").pack()
new_pass_entry = tk.Entry(create_frame, show="*")
new_pass_entry.pack()

tk.Label(create_frame, text="Role (admin/user)").pack()
new_role_entry = tk.Entry(create_frame)
new_role_entry.pack()

create_msg = tk.Label(create_frame, text="", fg="red")
create_msg.pack(pady=5)

def save_user():
    u = new_user_entry.get().strip()
    p = new_pass_entry.get().strip()
    r = new_role_entry.get().strip()

    if not u or not p or not r:
        create_msg.config(text="All fields required", fg="red")
        return

    if r not in ["admin", "user"]:
        create_msg.config(text="Role must be admin or user", fg="red")
        return

    if u in users:
        create_msg.config(text="User already exists", fg="red")
        return

    users[u] = {"password": p, "role": r}
    refresh_user_list()
    create_msg.config(text="User created successfully", fg="green")
    new_user_entry.delete(0, tk.END)
    new_pass_entry.delete(0, tk.END)
    new_role_entry.delete(0, tk.END)
    refresh_user_list()

tk.Button(create_frame, text="Save User", command=save_user).pack(pady=5)
tk.Button(create_frame, text="Back", command=lambda: show_frame(admin_frame)).pack()

# ============================
# صفحة Delete User
# ============================
tk.Label(delete_frame, text="Delete User", font=("Arial", 16)).pack(pady=10)

tk.Label(delete_frame, text="Username to delete").pack()
del_user_entry = tk.Entry(delete_frame)
del_user_entry.pack()

del_msg = tk.Label(delete_frame, text="", fg="red")
del_msg.pack(pady=5)

def delete_user():
    u = del_user_entry.get().strip()
    if u not in users:
        del_msg.config(text="User not found", fg="red")
        return
    if u == "admin":
        del_msg.config(text="Cannot delete main admin", fg="red")
        return
    del users[u]
    refresh_user_list()
    del_msg.config(text="User deleted", fg="green")
    del_user_entry.delete(0, tk.END)
    refresh_user_list()

tk.Button(delete_frame, text="Delete", command=delete_user).pack(pady=5)
tk.Button(delete_frame, text="Back", command=lambda: show_frame(admin_frame)).pack()

# ============================
# صفحة Change Password
# ============================
tk.Label(change_pass_frame, text="Change Password", font=("Arial", 16)).pack(pady=10)

tk.Label(change_pass_frame, text="Username").pack()
cp_user_entry = tk.Entry(change_pass_frame)
cp_user_entry.pack()

tk.Label(change_pass_frame, text="New Password").pack()
cp_pass_entry = tk.Entry(change_pass_frame, show="*")
cp_pass_entry.pack()

cp_msg = tk.Label(change_pass_frame, text="", fg="red")
cp_msg.pack(pady=5)

def save_new_password():
    u = cp_user_entry.get().strip()
    p = cp_pass_entry.get().strip()

    if u not in users:
        cp_msg.config(text="User not found", fg="red")
        return
    if not p:
        cp_msg.config(text="Password cannot be empty", fg="red")
        return

    users[u]["password"] = p
    refresh_user_list()
    cp_msg.config(text="Password updated", fg="green")
    cp_user_entry.delete(0, tk.END)
    cp_pass_entry.delete(0, tk.END)

tk.Button(change_pass_frame, text="Save", command=save_new_password).pack(pady=5)
tk.Button(change_pass_frame, text="Back", command=lambda: show_frame(admin_frame)).pack()

# ============================
# صفحة Change Role
# ============================
tk.Label(change_role_frame, text="Change Role", font=("Arial", 16)).pack(pady=10)

tk.Label(change_role_frame, text="Username").pack()
cr_user_entry = tk.Entry(change_role_frame)
cr_user_entry.pack()

tk.Label(change_role_frame, text="New Role (admin/user)").pack()
cr_role_entry = tk.Entry(change_role_frame)
cr_role_entry.pack()

cr_msg = tk.Label(change_role_frame, text="", fg="red")
cr_msg.pack(pady=5)

def save_new_role():
    u = cr_user_entry.get().strip()
    r = cr_role_entry.get().strip()

    if u not in users:
        cr_msg.config(text="User not found", fg="red")
        return
    if r not in ["admin", "user"]:
        cr_msg.config(text="Role must be admin or user", fg="red")
        return

    users[u]["role"] = r
    refresh_user_list()
    cr_msg.config(text="Role updated", fg="green")
    cr_user_entry.delete(0, tk.END)
    cr_role_entry.delete(0, tk.END)
    refresh_user_list()

tk.Button(change_role_frame, text="Save", command=save_new_role).pack(pady=5)
tk.Button(change_role_frame, text="Back", command=lambda: show_frame(admin_frame)).pack()

# ============================
# تشغيل أول صفحة
# ============================
show_frame(login_frame)
window.mainloop()