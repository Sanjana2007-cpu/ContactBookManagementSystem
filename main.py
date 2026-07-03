from database import Database
from modules.login import LoginWindow

# Create database and tables
Database()

# Open Login Window
app = LoginWindow()
app.run()