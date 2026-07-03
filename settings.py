import tkinter as tk
from tkinter import ttk, messagebox


class Settings:

    def __init__(self):

        self.window = tk.Toplevel()

        self.window.title("Settings")

        self.window.geometry("700x600")

        self.window.configure(bg="#F4F6F8")

        self.create_widgets()

    def create_widgets(self):

        tk.Label(
            self.window,
            text="Application Settings",
            font=("Segoe UI",22,"bold"),
            bg="#F4F6F8",
            fg="#0078D7"
        ).pack(pady=20)

        frame = tk.Frame(
            self.window,
            bg="#F4F6F8"
        )

        frame.pack(fill="both", expand=True, padx=40)

        # Admin Name

        tk.Label(
            frame,
            text="Administrator Name",
            bg="#F4F6F8",
            font=("Segoe UI",10,"bold")
        ).grid(row=0,column=0,sticky="w",pady=10)

        self.admin = ttk.Entry(frame,width=40)
        self.admin.insert(0,"Administrator")
        self.admin.grid(row=0,column=1,pady=10)

        # Email

        tk.Label(
            frame,
            text="Administrator Email",
            bg="#F4F6F8",
            font=("Segoe UI",10,"bold")
        ).grid(row=1,column=0,sticky="w",pady=10)

        self.email = ttk.Entry(frame,width=40)
        self.email.insert(0,"admin@gmail.com")
        self.email.grid(row=1,column=1,pady=10)

        # Theme

        tk.Label(
            frame,
            text="Theme",
            bg="#F4F6F8",
            font=("Segoe UI",10,"bold")
        ).grid(row=2,column=0,sticky="w",pady=10)

        self.theme = ttk.Combobox(
            frame,
            values=["Light","Dark"],
            state="readonly",
            width=37
        )

        self.theme.current(0)

        self.theme.grid(row=2,column=1,pady=10)

        # Backup Path

        tk.Label(
            frame,
            text="Backup Folder",
            bg="#F4F6F8",
            font=("Segoe UI",10,"bold")
        ).grid(row=3,column=0,sticky="w",pady=10)

        self.backup = ttk.Entry(frame,width=40)
        self.backup.insert(0,"backups/")
        self.backup.grid(row=3,column=1,pady=10)

        # Export Folder

        tk.Label(
            frame,
            text="Export Folder",
            bg="#F4F6F8",
            font=("Segoe UI",10,"bold")
        ).grid(row=4,column=0,sticky="w",pady=10)

        self.export = ttk.Entry(frame,width=40)
        self.export.insert(0,"exports/")
        self.export.grid(row=4,column=1,pady=10)

        # Notifications

        self.notify = tk.IntVar(value=1)

        ttk.Checkbutton(
            frame,
            text="Enable Notifications",
            variable=self.notify
        ).grid(row=5,columnspan=2,pady=20)

        # Buttons

        button_frame = tk.Frame(
            self.window,
            bg="#F4F6F8"
        )

        button_frame.pack(pady=20)

        ttk.Button(
            button_frame,
            text="Save Settings",
            command=self.save_settings
        ).grid(row=0,column=0,padx=10)

        ttk.Button(
            button_frame,
            text="Reset",
            command=self.reset_settings
        ).grid(row=0,column=1,padx=10)

        ttk.Button(
            button_frame,
            text="Close",
            command=self.window.destroy
        ).grid(row=0,column=2,padx=10)

    def save_settings(self):

        messagebox.showinfo(
            "Settings",
            "Settings Saved Successfully."
        )

    def reset_settings(self):

        self.admin.delete(0,tk.END)
        self.admin.insert(0,"Administrator")

        self.email.delete(0,tk.END)
        self.email.insert(0,"admin@gmail.com")

        self.theme.current(0)

        self.backup.delete(0,tk.END)
        self.backup.insert(0,"backups/")

        self.export.delete(0,tk.END)
        self.export.insert(0,"exports/")

        self.notify.set(1)

        messagebox.showinfo(
            "Settings",
            "Settings Reset Successfully."
        )