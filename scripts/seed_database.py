import os
import sys

# Add the project root to the python path
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from app import create_app, db
from app.models.user import User

def seed_data():
    """Seeds the database with initial data."""
    app = create_app()
    with app.app_context():
        # Seed admin user
        if not User.query.filter_by(email='admin@inventoryapp.com').first():
            admin_user = User(
                email='admin@inventoryapp.com',
                full_name='System Administrator',
                company_name='Demo Company',
                role='admin'
            )
            admin_user.set_password('admin') # Set a default password
            db.session.add(admin_user)
            print("Seeded admin user.")

        db.session.commit()
        print("Database seeded.")

if __name__ == '__main__':
    seed_data()
