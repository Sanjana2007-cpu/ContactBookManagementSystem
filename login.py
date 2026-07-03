from modules.register import RegisterWindow
from modules.dashboard import Dashboard
import tkinter as tk
from tkinter import ttk, messagebox
from database import Database


class LoginWindow:

    def __init__(self):

        self.db = Database()

        self.root = tk.Tk()

        self.root.title("Contact Book Management System")
        self.root.geometry("1400x800")
        self.root.state("zoomed")
        self.root.configure(bg="#EAF2F8")

        self.create_widgets()

    def create_widgets(self):

        # Main Background
        main_frame = tk.Frame(self.root, bg="#EAF2F8")
        main_frame.pack(fill="both", expand=True)

        # Login Card
        card = tk.Frame(
            main_frame,
            bg="white",
            relief="ridge",
            bd=2
        )

        card.place(
            relx=0.5,
            rely=0.5,
            anchor="center",
            width=500,
            height=550
        )

        # Title
        tk.Label(
            card,
            text="Contact Book",
            font=("Segoe UI", 28, "bold"),
            fg="#0078D7",
            bg="white"
        ).pack(pady=(35, 5))

        tk.Label(
            card,
            text="Login to Continue",
            font=("Segoe UI", 12),
            fg="gray",
            bg="white"
        ).pack(pady=(0, 30))

        # Username
        tk.Label(
            card,
            text="Username",
            font=("Segoe UI", 11, "bold"),
            bg="white"
        ).pack(anchor="w", padx=45)

        self.username = ttk.Entry(
            card,
            font=("Segoe UI", 12)
        )
        self.username.pack(fill="x", padx=45, pady=(5, 20))

        # Password
        tk.Label(
            card,
            text="Password",
            font=("Segoe UI", 11, "bold"),
            bg="white"
        ).pack(anchor="w", padx=45)

        self.password = ttk.Entry(
            card,
            show="*",
            font=("Segoe UI", 12)
        )
        self.password.pack(fill="x", padx=45, pady=(5, 10))

        # Show Password
        self.show_password = tk.BooleanVar()

        ttk.Checkbutton(
            card,
            text="Show Password",
            variable=self.show_password,
            command=self.toggle_password
        ).pack(anchor="w", padx=45, pady=(0, 20))

        # Login Button
        ttk.Button(
            card,
            text="Login",
            command=self.login
        ).pack(fill="x", padx=45, pady=10)

        # Create Account Button
        ttk.Button(
            card,
            text="Create Account",
            command=self.register
        ).pack(fill="x", padx=45, pady=5)

        # Forgot Password Button
        ttk.Button(
            card,
            text="Forgot Password",
            command=self.forgot_password
        ).pack(fill="x", padx=45, pady=5)

    def toggle_password(self):

        if self.show_password.get():
            self.password.config(show="")
        else:
            self.password.config(show="*")

    def login(self):

        username = self.username.get().strip()
        password = self.password.get().strip()

        if username == "" or password == "":
            messagebox.showwarning(
                "Warning",
                "Please enter Username and Password."
            )
            return

        user = self.db.verify_login(username, password)

        if user:
            messagebox.showinfo(
                "Success",
                "Login Successful!"
            )

            self.root.destroy()
            Dashboard()

            # Dashboard will be opened here in the next step.

        else:
            messagebox.showerror(
                "Login Failed",
                "Invalid Username or Password."
            )

    def register(self):

     RegisterWindow(self.root)

    def forgot_password(self):

     messagebox.showinfo(
        "Forgot Password",
        "Forgot Password module is under development."
     )

    def run(self):
        self.root.mainloop()