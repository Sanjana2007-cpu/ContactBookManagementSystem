import tkinter as tk
from tkinter import ttk, messagebox
from database import Database


class RegisterWindow:

    def __init__(self, parent):

        self.db = Database()

        self.window = tk.Toplevel(parent)
        self.window.title("Create Account")
        self.window.geometry("500x550")
        self.window.resizable(False, False)
        self.window.configure(bg="#EAF2F8")

        self.create_widgets()

    def create_widgets(self):

        tk.Label(
            self.window,
            text="Create New Account",
            font=("Segoe UI", 20, "bold"),
            bg="#EAF2F8",
            fg="#0078D7"
        ).pack(pady=20)

        # Username
        tk.Label(
            self.window,
            text="Username",
            bg="#EAF2F8",
            font=("Segoe UI", 10, "bold")
        ).pack(anchor="w", padx=40)

        self.username = ttk.Entry(self.window, font=("Segoe UI", 11))
        self.username.pack(fill="x", padx=40, pady=5)

        # Email
        tk.Label(
            self.window,
            text="Email",
            bg="#EAF2F8",
            font=("Segoe UI", 10, "bold")
        ).pack(anchor="w", padx=40)

        self.email = ttk.Entry(self.window, font=("Segoe UI", 11))
        self.email.pack(fill="x", padx=40, pady=5)

        # Password
        tk.Label(
            self.window,
            text="Password",
            bg="#EAF2F8",
            font=("Segoe UI", 10, "bold")
        ).pack(anchor="w", padx=40)

        self.password = ttk.Entry(
            self.window,
            show="*",
            font=("Segoe UI", 11)
        )
        self.password.pack(fill="x", padx=40, pady=5)

        # Confirm Password
        tk.Label(
            self.window,
            text="Confirm Password",
            bg="#EAF2F8",
            font=("Segoe UI", 10, "bold")
        ).pack(anchor="w", padx=40)

        self.confirm = ttk.Entry(
            self.window,
            show="*",
            font=("Segoe UI", 11)
        )
        self.confirm.pack(fill="x", padx=40, pady=5)

        ttk.Button(
            self.window,
            text="Create Account",
            command=self.register
        ).pack(fill="x", padx=40, pady=25)

    def register(self):

        username = self.username.get().strip()
        email = self.email.get().strip()
        password = self.password.get().strip()
        confirm = self.confirm.get().strip()

        if "" in (username, email, password, confirm):

            messagebox.showwarning(
                "Warning",
                "Please fill all fields."
            )

            return

        if password != confirm:

            messagebox.showerror(
                "Error",
                "Passwords do not match."
            )

            return

        try:

            self.db.cursor.execute(
                """
                INSERT INTO users(username,password,email)
                VALUES(?,?,?)
                """,
                (username, password, email)
            )

            self.db.connection.commit()

            messagebox.showinfo(
                "Success",
                "Account Created Successfully."
            )

            self.window.destroy()

        except:

            messagebox.showerror(
                "Error",
                "Username already exists."
            )