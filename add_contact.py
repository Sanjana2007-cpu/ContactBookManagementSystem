import tkinter as tk
from tkinter import ttk, messagebox, filedialog
from database import Database


class AddContact:

    def __init__(self):

        self.db = Database()

        self.photo_path = ""

        self.window = tk.Toplevel()

        self.window.title("Add New Contact")

        self.window.state("zoomed")

        self.window.configure(bg="#EEF3F8")

        self.create_widgets()

    def create_widgets(self):

        # ================= TITLE =================

        title = tk.Label(
            self.window,
            text="Add New Contact",
            font=("Segoe UI", 24, "bold"),
            fg="#0078D7",
            bg="#EEF3F8"
        )

        title.pack(pady=15)
        # ================= CARD =================

        card = tk.Frame(
            self.window,
            bg="white",
            bd=1,
            relief="solid"
        )

        card.pack(
            padx=20,
            pady=10,
            fill="both",
            expand=True
        )

        # ================= LEFT FRAME =================

        left = tk.Frame(card, bg="white")
        left.pack(side="left", padx=40, pady=30)

        # ================= RIGHT FRAME =================

        right = tk.Frame(card, bg="white")
        right.pack(side="left", padx=40, pady=30)

        # ---------------- LEFT ----------------

        tk.Label(left,text="First Name",bg="white",font=("Segoe UI",10,"bold")).grid(row=0,column=0,sticky="w",pady=8)
        self.first_name=ttk.Entry(left,width=35)
        self.first_name.grid(row=0,column=1,pady=8)

        tk.Label(left,text="Last Name",bg="white",font=("Segoe UI",10,"bold")).grid(row=1,column=0,sticky="w",pady=8)
        self.last_name=ttk.Entry(left,width=35)
        self.last_name.grid(row=1,column=1,pady=8)

        tk.Label(left,text="Phone",bg="white",font=("Segoe UI",10,"bold")).grid(row=2,column=0,sticky="w",pady=8)
        self.phone=ttk.Entry(left,width=35)
        self.phone.grid(row=2,column=1,pady=8)

        tk.Label(left,text="Alternate Phone",bg="white",font=("Segoe UI",10,"bold")).grid(row=3,column=0,sticky="w",pady=8)
        self.alt_phone=ttk.Entry(left,width=35)
        self.alt_phone.grid(row=3,column=1,pady=8)

        tk.Label(left,text="Email",bg="white",font=("Segoe UI",10,"bold")).grid(row=4,column=0,sticky="w",pady=8)
        self.email=ttk.Entry(left,width=35)
        self.email.grid(row=4,column=1,pady=8)

        tk.Label(left,text="Company",bg="white",font=("Segoe UI",10,"bold")).grid(row=5,column=0,sticky="w",pady=8)
        self.company=ttk.Entry(left,width=35)
        self.company.grid(row=5,column=1,pady=8)

        tk.Label(left,text="Designation",bg="white",font=("Segoe UI",10,"bold")).grid(row=6,column=0,sticky="w",pady=8)
        self.designation=ttk.Entry(left,width=35)
        self.designation.grid(row=6,column=1,pady=8)

        tk.Label(left,text="Website",bg="white",font=("Segoe UI",10,"bold")).grid(row=7,column=0,sticky="w",pady=8)
        self.website=ttk.Entry(left,width=35)
        self.website.grid(row=7,column=1,pady=8)

        tk.Label(left,text="Address",bg="white",font=("Segoe UI",10,"bold")).grid(row=8,column=0,sticky="w",pady=8)
        self.address=ttk.Entry(left,width=35)
        self.address.grid(row=8,column=1,pady=8)

                # ================= RIGHT SIDE =================

        tk.Label(right, text="City", bg="white",
                 font=("Segoe UI",10,"bold")).grid(row=0,column=0,sticky="w",pady=8)

        self.city = ttk.Entry(right,width=35)
        self.city.grid(row=0,column=1,pady=8)


        tk.Label(right,text="State",bg="white",
                 font=("Segoe UI",10,"bold")).grid(row=1,column=0,sticky="w",pady=8)

        self.state = ttk.Entry(right,width=35)
        self.state.grid(row=1,column=1,pady=8)


        tk.Label(right,text="Country",bg="white",
                 font=("Segoe UI",10,"bold")).grid(row=2,column=0,sticky="w",pady=8)

        self.country = ttk.Entry(right,width=35)
        self.country.grid(row=2,column=1,pady=8)


        tk.Label(right,text="Pincode",bg="white",
                 font=("Segoe UI",10,"bold")).grid(row=3,column=0,sticky="w",pady=8)

        self.pincode = ttk.Entry(right,width=35)
        self.pincode.grid(row=3,column=1,pady=8)


        tk.Label(right,text="Category",bg="white",
                 font=("Segoe UI",10,"bold")).grid(row=4,column=0,sticky="w",pady=8)

        self.category = ttk.Combobox(
            right,
            width=32,
            state="readonly",
            values=[
                "Family",
                "Friends",
                "Office",
                "College",
                "Emergency",
                "Business",
                "Others"
            ]
        )

        self.category.current(0)

        self.category.grid(row=4,column=1,pady=8)


        tk.Label(right,text="Date of Birth",bg="white",
                 font=("Segoe UI",10,"bold")).grid(row=5,column=0,sticky="w",pady=8)

        self.dob = ttk.Entry(right,width=35)
        self.dob.insert(0,"DD/MM/YYYY")
        self.dob.grid(row=5,column=1,pady=8)


        tk.Label(right,text="Gender",bg="white",
                 font=("Segoe UI",10,"bold")).grid(row=6,column=0,sticky="w",pady=8)

        self.gender = tk.StringVar(value="Male")

        gender_frame = tk.Frame(right,bg="white")
        gender_frame.grid(row=6,column=1,sticky="w")

        ttk.Radiobutton(
            gender_frame,
            text="Male",
            variable=self.gender,
            value="Male"
        ).pack(side="left")

        ttk.Radiobutton(
            gender_frame,
            text="Female",
            variable=self.gender,
            value="Female"
        ).pack(side="left")

        ttk.Radiobutton(
            gender_frame,
            text="Other",
            variable=self.gender,
            value="Other"
        ).pack(side="left")
        
        tk.Label(
            right,
            text="Notes",
            bg="white",
            font=("Segoe UI",10,"bold")
        ).grid(row=7,column=0,sticky="nw",pady=8)

        self.notes = tk.Text(
            right,
            width=30,
            height=5
        )

        self.notes.grid(row=7,column=1,pady=8)


        self.favorite = tk.IntVar()

        ttk.Checkbutton(
            right,
            text="Favourite Contact",
            variable=self.favorite
        ).grid(row=8,column=1,sticky="w",pady=10)


        ttk.Button(
            right,
            text="Upload Photo",
            command=self.upload_photo
        ).grid(row=9,column=1,sticky="w",pady=10)


        self.photo_label = tk.Label(
            right,
            text="No Image Selected",
            bg="white",
            fg="gray"
        )

        self.photo_label.grid(row=10,column=1,sticky="w")

                # ================= BUTTONS =================

        button_frame = tk.Frame(
            card,
            bg="#EEF3F8"
        )

        button_frame.pack(side="bottom", pady=45)
                          
                        
        ttk.Button(
            button_frame,
            text="💾 Save Contact",
            command=self.save_contact
        ).grid(row=0,column=0,padx=15)

        ttk.Button(
            button_frame,
            text="🧹 Clear",
            command=self.clear_form
        ).grid(row=0,column=1,padx=15)

        ttk.Button(
            button_frame,
            text="❌ Close",
            command=self.window.destroy
        ).grid(row=0,column=2,padx=15)

    def upload_photo(self):

        filename = filedialog.askopenfilename(

            title="Select Contact Photo",

            filetypes=[
                ("Image Files","*.png *.jpg *.jpeg")
            ]
        )

        if filename:

            self.photo_path = filename

            self.photo_label.config(
                text=filename.split("/")[-1],
                fg="green"
            )
    
    def save_contact(self):

        if self.first_name.get()=="" or self.phone.get()=="":

            messagebox.showwarning(

                "Warning",

                "First Name and Phone Number are required."

            )

            return

        data=(

            self.first_name.get(),

            self.last_name.get(),

            "",

            self.gender.get(),

            self.dob.get(),

            self.phone.get(),

            self.alt_phone.get(),

            self.email.get(),

            self.company.get(),

            self.designation.get(),

            self.website.get(),

            self.address.get(),

            self.city.get(),

            self.state.get(),

            self.country.get(),

            self.pincode.get(),

            self.category.get(),

            self.favorite.get(),

            self.notes.get("1.0","end").strip(),

            self.photo_path

        )

        try:

            self.db.add_contact(data)

            messagebox.showinfo(

                "Success",

                "Contact Added Successfully."

            )

            self.clear_form()

        except Exception as e:

            messagebox.showerror(

                "Error",

                str(e)

            )

    def clear_form(self):

        self.first_name.delete(0,tk.END)

        self.last_name.delete(0,tk.END)

        self.phone.delete(0,tk.END)

        self.alt_phone.delete(0,tk.END)

        self.email.delete(0,tk.END)

        self.company.delete(0,tk.END)

        self.designation.delete(0,tk.END)

        self.website.delete(0,tk.END)

        self.address.delete(0,tk.END)

        self.city.delete(0,tk.END)

        self.state.delete(0,tk.END)

        self.country.delete(0,tk.END)

        self.pincode.delete(0,tk.END)

        self.category.current(0)

        self.gender.set("Male")

        self.favorite.set(0)

        self.dob.delete(0,tk.END)

        self.dob.insert(0,"DD/MM/YYYY")

        self.notes.delete("1.0",tk.END)

        self.photo_path=""

        self.photo_label.config(

            text="No Image Selected",

            fg="gray"

        )