import sqlite3
import os
from config import DATABASE_PATH, DATABASE_FOLDER
from modules.settings import Settings


class Database:

    def __init__(self):
     os.makedirs(DATABASE_FOLDER, exist_ok=True)

     self.connection = sqlite3.connect(DATABASE_PATH)
     self.connection.row_factory = sqlite3.Row
     self.cursor = self.connection.cursor()

     self.create_tables()
     self.create_default_admin()

    def verify_login(self, username, password):

     self.cursor.execute(
        """
        SELECT * FROM users
        WHERE username=? AND password=?
        """,
        (username, password)
     )

     return self.cursor.fetchone()
    def create_tables(self):

        # ---------------- USERS ----------------

        self.cursor.execute("""
        CREATE TABLE IF NOT EXISTS users(

            id INTEGER PRIMARY KEY AUTOINCREMENT,

            username TEXT UNIQUE,

            password TEXT,

            email TEXT,

            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP

        )
        """)

        # ---------------- CONTACTS ----------------

        self.cursor.execute("""
        CREATE TABLE IF NOT EXISTS contacts(

            id INTEGER PRIMARY KEY AUTOINCREMENT,

            first_name TEXT NOT NULL,

            last_name TEXT,

            nickname TEXT,

            gender TEXT,

            dob TEXT,

            phone TEXT UNIQUE NOT NULL,

            alternate_phone TEXT,

            email TEXT,

            company TEXT,

            designation TEXT,

            website TEXT,

            address TEXT,

            city TEXT,

            state TEXT,

            country TEXT,

            pincode TEXT,

            category TEXT,

            favourite INTEGER DEFAULT 0,

            notes TEXT,

            profile_image TEXT,

            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,

            updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP

        )
        """)

        # ---------------- CATEGORY ----------------

        self.cursor.execute("""
        CREATE TABLE IF NOT EXISTS categories(

            id INTEGER PRIMARY KEY AUTOINCREMENT,

            category_name TEXT UNIQUE

        )
        """)

        # ---------------- ACTIVITY ----------------

        self.cursor.execute("""
        CREATE TABLE IF NOT EXISTS activity_logs(

            id INTEGER PRIMARY KEY AUTOINCREMENT,

            contact_id INTEGER,

            activity TEXT,

            activity_time TIMESTAMP DEFAULT CURRENT_TIMESTAMP

        )
        """)

        # ---------------- RECYCLE BIN ----------------

        self.cursor.execute("""
        CREATE TABLE IF NOT EXISTS recycle_bin(

            id INTEGER PRIMARY KEY AUTOINCREMENT,

            first_name TEXT,

            last_name TEXT,

            phone TEXT,

            email TEXT,

            deleted_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP

        )
        """)

        # ---------------- SETTINGS ----------------

        self.cursor.execute("""
        CREATE TABLE IF NOT EXISTS settings(

            id INTEGER PRIMARY KEY AUTOINCREMENT,

            theme TEXT,

            backup_location TEXT

        )
        """)

        self.connection.commit()

    # ======================================
    # CONTACT FUNCTIONS
    # ======================================
    def create_default_admin(self):

     self.cursor.execute(
        "SELECT * FROM users WHERE username=?",
        ("admin",)
     )

     user = self.cursor.fetchone()

     if user is None:

        self.cursor.execute("""
            INSERT INTO users(username, password, email)
            VALUES(?,?,?)
        """,
        (
            "admin",
            "admin123",
            "admin@gmail.com"
        ))

        self.connection.commit()

    def add_contact(self, data):

        self.cursor.execute("""
        INSERT INTO contacts(

        first_name,
        last_name,
        nickname,
        gender,
        dob,
        phone,
        alternate_phone,
        email,
        company,
        designation,
        website,
        address,
        city,
        state,
        country,
        pincode,
        category,
        favourite,
        notes,
        profile_image

        )

        VALUES(?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?)

        """, data)

        self.connection.commit()

    def get_contacts(self):

        self.cursor.execute("""
        SELECT *
        FROM contacts
        ORDER BY first_name
        """)

        return self.cursor.fetchall()

    def get_contact(self, contact_id):

        self.cursor.execute("""
        SELECT *
        FROM contacts
        WHERE id=?
        """, (contact_id,))

        return self.cursor.fetchone()

    def update_contact(self, data):

        self.cursor.execute("""

        UPDATE contacts

        SET

        first_name=?,
        last_name=?,
        nickname=?,
        gender=?,
        dob=?,
        phone=?,
        alternate_phone=?,
        email=?,
        company=?,
        designation=?,
        website=?,
        address=?,
        city=?,
        state=?,
        country=?,
        pincode=?,
        category=?,
        favourite=?,
        notes=?,
        profile_image=?,

        updated_at=CURRENT_TIMESTAMP

        WHERE id=?

        """, data)

        self.connection.commit()

    def delete_contact(self, contact_id):

        self.cursor.execute("""

        DELETE FROM contacts

        WHERE id=?

        """, (contact_id,))

        self.connection.commit()

    def search_contact(self, keyword):

        self.cursor.execute("""

        SELECT *

        FROM contacts

        WHERE

        first_name LIKE ?

        OR

        last_name LIKE ?

        OR

        phone LIKE ?

        OR

        email LIKE ?

        OR

        company LIKE ?

        """,

        (f"%{keyword}%",
         f"%{keyword}%",
         f"%{keyword}%",
         f"%{keyword}%",
         f"%{keyword}%"))

        return self.cursor.fetchall()
    
    def add_to_favorites(self, contact_id):

     self.cursor.execute(
        """
        UPDATE contacts
        SET favourite=1
        WHERE id=?
        """,
        (contact_id,)
     )

     self.connection.commit()

    def remove_from_favorites(self, contact_id):

     self.cursor.execute(
        """
        UPDATE contacts
        SET favourite=0
        WHERE id=?
        """,
        (contact_id,)
     )

     self.connection.commit()

    def get_favorite_count(self):

     self.cursor.execute(
        """
        SELECT COUNT(*)
        FROM contacts
        WHERE favourite=1
        """
     )

     return self.cursor.fetchone()[0]
    def add_to_favorites(self, contact_id):

     self.cursor.execute(
        """
        UPDATE contacts
        SET favourite=1
        WHERE id=?
        """,
        (contact_id,)
     )

     self.connection.commit()

    def remove_from_favorites(self, contact_id):

     self.cursor.execute(
        """
        UPDATE contacts
        SET favourite=0
        WHERE id=?
        """,
        (contact_id,)
     )

     self.connection.commit()

    def get_favorite_count(self):

     self.cursor.execute(
        """
        SELECT COUNT(*)
        FROM contacts
        WHERE favourite=1
        """
     )

     return self.cursor.fetchone()[0]
    
    def get_favorite_count(self):

     self.cursor.execute(
        """
        SELECT COUNT(*)
        FROM contacts
        WHERE favourite=1
        """
     )

     return self.cursor.fetchone()[0]
    

    def close(self):

        self.connection.close()