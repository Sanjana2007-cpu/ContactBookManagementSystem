from modules.add_contact import AddContact
from modules.view_contacts import ViewContacts
from modules.settings import Settings
from database import Database
from datetime import datetime
import tkinter as tk
from tkinter import ttk


class Dashboard:

    def __init__(self):

        self.root = tk.Tk()

        self.root.title("Contact Book Management System - Dashboard")
        self.root.state("zoomed")
        self.root.configure(bg="#F4F6F8")
        self.db = Database()
        self.create_widgets()

        self.root.mainloop()

    def create_widgets(self):

        # ================= HEADER =================

        header = tk.Frame(
            self.root,
            bg="#0078D7",
            height=70
        )

        header.pack(fill="x")

        title = tk.Label(
            header,
            text="Contact Book Management System",
            font=("Segoe UI", 22, "bold"),
            bg="#0078D7",
            fg="white"
        )

        title.pack(side="left", padx=20, pady=15)

        # ================= SIDEBAR =================

        sidebar = tk.Frame(
            self.root,
            bg="#2D3E50",
            width=220
        )

        sidebar.pack(side="left", fill="y")

        buttons = [

            ("Dashboard",None),

            ("Add Contact",self.open_add_contact),

            ("View Contacts",self.open_view_contacts),

            ("Search Contact",None),

            ("Reports",None),

            ("Backup",None),

            ("Settings",self.open_settings),

            ("Logout",self.logout)

  ]

        for text,command in buttons:

            ttk.Button(
                sidebar,
                text=text,
                width=22,
                command=command
            ).pack(pady=8, padx=15)

        # ================= MAIN AREA =================

        main = tk.Frame(
            self.root,
            bg="#F4F6F8"
        )

        main.pack(fill="both", expand=True)

        tk.Label(
            main,
            text="Dashboard",
            font=("Segoe UI", 26, "bold"),
            bg="#F4F6F8"
        ).pack(pady=20)

        # ===== Cards =====

        card_frame = tk.Frame(
            main,
            bg="#F4F6F8"
        )

        card_frame.pack(pady=20)
        card_frame.grid_columnconfigure(0, minsize=300)
        card_frame.grid_columnconfigure(1, minsize=300)

        card_frame.grid_rowconfigure(0, minsize=220)
        card_frame.grid_rowconfigure(1, minsize=220)

        self.total_label = self.create_card(card_frame, "👥 Total Contacts ", str(self.get_total_contacts()), 0, 0)
        self.favourites_label = self.create_card(card_frame, " ⭐ Favorites      ", str(self.get_total_favourites()), 0, 1)
        self.categories_label = self.create_card(card_frame, " 📁 Categories     ", str(self.get_total_categories()), 1, 0)
        self.birthdays_label = self.create_card(card_frame, " 🎂 Birthdays      ", str(self.get_birthdays()), 1, 1)

    def create_card(self, parent, title, value, row, column):

     CARD_WIDTH = 240
     CARD_HEIGHT = 170

     frame = tk.Frame(
        parent,
        bg="white",
        bd=2,
        relief="solid",
        width=CARD_WIDTH,
        height=CARD_HEIGHT
     )

     frame.grid(
        row=row,
        column=column,
        padx=25,
        pady=25
     )

     frame.grid_propagate(False)

     title_label = tk.Label(
        frame,
        text=title,
        font=("Segoe UI", 15, "bold"),
        bg="white",
        wraplength=180,      # Wrap long titles if needed
        justify="center"
     )

     title_label.pack(pady=(25,10))

     value_label = tk.Label(
        frame,
        text=value,
        font=("Segoe UI", 34, "bold"),
        fg="#0078D7",
        bg="white"
     )

     value_label.pack(expand=True)
     return value_label
    
    def open_add_contact(self):
       AddContact()
        

    def logout(self):
        self.root.destroy()

    def open_view_contacts(self):
        ViewContacts(self)

    def open_settings(self):

     Settings()

    def get_total_contacts(self):

     contacts = self.db.get_contacts()

     return len(contacts)
    def get_total_favourites(self):

     contacts = self.db.get_contacts()

     count = 0

     for contact in contacts:

        if contact["favourite"] == 1:
            count += 1

     return count
    
    def get_total_categories(self):

     contacts = self.db.get_contacts()

     categories = set()

     for contact in contacts:

        if contact["category"]:
            categories.add(contact["category"])

     return len(categories)
    

    def get_birthdays(self):

     contacts = self.db.get_contacts()

     today = datetime.today().strftime("%d/%m")

     count = 0

     for contact in contacts:

        dob = contact["dob"]

        if dob:

            if dob[:5] == today:
                count += 1

     return count
    
    def refresh_dashboard(self):

     self.total_label.config(
        text=self.get_total_contacts()
    )

     self.favourites_label.config(
        text=self.get_total_favourites()
    )

     self.category_label.config(
        text=self.get_total_categories()
    )

     self.birthday_label.config(
        text=self.get_birthdays()
    )
     
    def apply_light_theme(self):

     self.root.configure(bg="#F4F6F8") 
 
    def apply_dark_theme(self):

     self.root.configure(bg="#1E1E1E")