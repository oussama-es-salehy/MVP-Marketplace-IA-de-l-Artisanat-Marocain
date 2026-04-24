import sys
import os

# Ensure the environment is set up (though we are running this directly)
# We need to make sure the root directory and backend are in the path for imports to work
sys.path.append(os.getcwd())
sys.path.append(os.path.join(os.getcwd(), 'backend'))

from models.users import User

def create_admin():
    print("Creating admin account...")
    
    # Check if admin already exists
    existing = User.objects(username="admin").first()
    if existing:
        print("Admin user already exists.")
        return

    admin = User(
        username="admin",
        email="admin@example.com",
        name="Administrator",
        role="admin"
    )
    admin.set_password("admin123")
    admin.save()
    print("Admin account created successfully!")
    print("Username: admin")
    print("Password: admin123")

if __name__ == "__main__":
    create_admin()
