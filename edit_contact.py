import tkinter as tk
from tkinter import ttk, messagebox
from database import Database


class EditContact:

    def __init__(self, contact, dashboard):

        self.db = Database()
        self.contact = contact
        self.dashboard = dashboard

        self.window = tk.Toplevel()

        self.window.title("Edit Contact")
        self.window.geometry("700x600")
        self.window.configure(bg="#F4F6F8")

        self.create_widgets()

    def create_widgets(self):

        title = tk.Label(
            self.window,
            text="Edit Contact",
            font=("Segoe UI",20,"bold"),
            bg="#F4F6F8",
            fg="#0078D7"
        )

        title.pack(pady=20)

        form = tk.Frame(
            self.window,
            bg="#F4F6F8"
        )

        form.pack(pady=10)

        labels = [
            ("First Name","first_name"),
            ("Last Name","last_name"),
            ("Phone","phone"),
            ("Email","email"),
            ("Company","company")
        ]

        self.entries = {}

        for row,(text,key) in enumerate(labels):

            tk.Label(
                form,
                text=text,
                bg="#F4F6F8",
                font=("Segoe UI",10,"bold")
            ).grid(row=row,column=0,padx=15,pady=10,sticky="w")

            entry = ttk.Entry(
                form,
                width=40
            )

            entry.grid(row=row,column=1,padx=15,pady=10)

            entry.insert(0,self.contact[key])

            self.entries[key]=entry

        ttk.Button(
            self.window,
            text="Update Contact",
            command=self.update_contact
        ).pack(pady=20)

    def update_contact(self):

        try:

            data = (

                self.entries["first_name"].get(),
                self.entries["last_name"].get(),
                self.contact["nickname"],
                self.contact["gender"],
                self.contact["dob"],
                self.entries["phone"].get(),
                self.contact["alternate_phone"],
                self.entries["email"].get(),
                self.entries["company"].get(),
                self.contact["designation"],
                self.contact["website"],
                self.contact["address"],
                self.contact["city"],
                self.contact["state"],
                self.contact["country"],
                self.contact["pincode"],
                self.contact["category"],
                self.contact["favourite"],
                self.contact["notes"],
                self.contact["profile_image"],
                self.contact["id"]

            )

            self.db.update_contact(data)

            messagebox.showinfo(
                "Success",
                "Contact Updated Successfully."
            )
            self.dashboard.refresh_dashboard()

            self.window.destroy()

        except Exception as e:

            messagebox.showerror(
                "Error",
                str(e)
            )