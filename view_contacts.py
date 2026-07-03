from modules.edit_contact import EditContact
import tkinter as tk
from tkinter import ttk, messagebox
from database import Database


class ViewContacts:

    def __init__(self,dashboard=None):

        self.dashboard = dashboard
        self.db = Database()

        self.window = tk.Toplevel()

        self.window.title("View Contacts")

        self.window.geometry("1200x700")

        self.window.configure(bg="#F4F6F8")

        self.create_widgets()

        self.load_contacts()

    def create_widgets(self):

        title = tk.Label(
            self.window,
            text="All Contacts",
            font=("Segoe UI",22,"bold"),
            bg="#F4F6F8",
            fg="#0078D7"
        )

        title.pack(pady=15)

        # Search Frame

        search_frame = tk.Frame(
            self.window,
            bg="#F4F6F8"
        )

        search_frame.pack(fill="x", padx=20)

        tk.Label(
            search_frame,
            text="Search",
            bg="#F4F6F8",
            font=("Segoe UI",11,"bold")
        ).pack(side="left")

        self.search_entry = ttk.Entry(
            search_frame,
            width=40
        )

        self.search_entry.pack(side="left", padx=10)

        ttk.Button(
            search_frame,
            text="Search",
            command=self.search_contact
        ).pack(side="left")

        ttk.Button(
            search_frame,
            text="Refresh",
            command=self.load_contacts
        ).pack(side="left", padx=10)

        self.total_label = tk.Label(

        self.window,

        text="Total Contacts : 0",

       font=("Segoe UI",11,"bold"),

       bg="#F4F6F8",

       fg="#0078D7"

      )

        self.total_label.pack(anchor="w", padx=20)

        # Table

        columns = (
            "ID",
            "First Name",
            "Last Name",
            "Phone",
            "Email",
            "Favourite"
        )

        self.tree = ttk.Treeview(
            self.window,
            columns=columns,
            show="headings"
        )

        for col in columns:

            self.tree.heading("ID", text="ID")
            self.tree.column("ID", width=60, anchor="center")

            self.tree.heading("First Name", text="First Name")
            self.tree.column("First Name", width=180)

            self.tree.heading("Last Name", text="Last Name")
            self.tree.column("Last Name", width=180)

            self.tree.heading("Phone", text="Phone")
            self.tree.column("Phone", width=150)

            self.tree.heading("Email", text="Email")
            self.tree.column("Email", width=260)

            self.tree.heading("Favourite", text="Favourite")
            self.tree.column("Favourite", width=100, anchor="center")

        self.tree.pack(
            fill="both",
            expand=True,
            padx=20,
            pady=20
        )
        self.tree.bind("<Double-1>", self.edit_contact)

        # ================= Buttons =================

        button_frame = tk.Frame(
        self.window,
        bg="#F4F6F8"
        )

        button_frame.pack(pady=65)

        ttk.Button(
        button_frame,
        text="⭐ Add to Favorites",
        command=self.add_favorite
        ).grid(row=0, column=0, padx=8)

        ttk.Button(
        button_frame,
        text="❌ Remove Favorite",
        command=self.remove_favorite
        ).grid(row=0, column=1, padx=8)

        ttk.Button(
        button_frame,
        text="⭐ View Favorites",
        command=self.view_favorites
        ).grid(row=0, column=2, padx=8)

        ttk.Button(
        button_frame,
        text="🗑 Delete Selected",
        command=self.delete_contact
        ).grid(row=0, column=3, padx=8)

        ttk.Button(
        button_frame,
        text="🔄 Refresh",
        command=self.load_contacts
        ).grid(row=0, column=4, padx=8)

        ttk.Button(
        button_frame,
        text="❌ Close",
        command=self.window.destroy
        ).grid(row=0, column=5, padx=8)

    def load_contacts(self):

        for row in self.tree.get_children():
            self.tree.delete(row)

        contacts = self.db.get_contacts()
        self.total_label.config(

        text=f"Total Contacts : {len(contacts)}"

        )

        for contact in contacts:

            self.tree.insert(
                "",
                tk.END,
                values=(
                    contact["id"],
                    contact["first_name"],
                    contact["last_name"],
                    contact["phone"],
                    contact["email"],
                    "⭐" if contact["favourite"] else ""
                )
            )

    def search_contact(self):

        keyword = self.search_entry.get().strip()

        for row in self.tree.get_children():
            self.tree.delete(row)

        contacts = self.db.search_contact(keyword)
        self.total_label.config(

        text=f"Search Results : {len(contacts)}"

       )

        for contact in contacts:

            self.tree.insert(
                "",
                tk.END,
                values=(
                    contact["id"],
                    contact["first_name"],
                    contact["last_name"],
                    contact["phone"],
                    contact["email"],
                    "⭐" if contact["favourite"] else ""    
                )
            )
    def edit_contact(self, event):

     selected = self.tree.selection()

     if not selected:
        return

     item = self.tree.item(selected[0])

     contact_id = item["values"][0]

     contact = self.db.get_contact(contact_id)

     EditContact(contact,self.dashboard)

     self.window.wait_window()

     self.load_contacts()
    def delete_contact(self):

        selected = self.tree.selection()

        if not selected:

            messagebox.showwarning(
                "Warning",
                "Please select a contact."
            )
            return

        item = self.tree.item(selected[0])

        contact_id = item["values"][0]

        confirm = messagebox.askyesno(
            "Delete",
            "Are you sure you want to delete this contact?"
        )

        if confirm: 

            self.db.delete_contact(contact_id)

            self.load_contacts()
            if self.dashboard:
             self.dashboard.refresh_dashboard()

            messagebox.showinfo(
                "Success",
                "Contact Deleted Successfully."
            )

    def add_favorite(self):

     selected = self.tree.selection()

     if not selected:
        messagebox.showwarning(
            "Warning",
            "Please select a contact."
        )
        return

     contact_id = self.tree.item(selected[0])["values"][0]

     self.db.add_to_favorites(contact_id)

     self.load_contacts()
     if self.dashboard:
      self.dashboard.refresh_dashboard()

    def remove_favorite(self):
        selected = self.tree.selection()
    
        if not selected:
            messagebox.showwarning(
                "Warning",
                "Please select a contact."
            )
            return
    
        contact_id = self.tree.item(selected[0])["values"][0]
    
        self.db.remove_from_favorites(contact_id)
    
        self.load_contacts()
        if self.dashboard:
         self.dashboard.refresh_dashboard()

    def view_favorites(self):

        for row in self.tree.get_children():
            self.tree.delete(row)

        contacts = self.db.get_favorites()

        for contact in contacts:

            self.tree.insert(
                "",
                tk.END,
                values=(
                    contact["id"],
                    contact["first_name"] + " " + contact["last_name"],
                    contact["phone"],
                    contact["email"],
                    "⭐" if contact["favourite"] else ""    
                )
            ) 