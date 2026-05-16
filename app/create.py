from pathlib import Path
from sqlalchemy.orm import Session
from app.database import SessionLocal
from app.models import User

def create_user(username: str, email: str):
    # Open a fresh session just for this operation
    with SessionLocal() as session:
        # Start a database transaction
        with session.begin():
            new_user = User(username=username, email=email)
            session.add(new_user)
            
        # Context manager automatically COMMITS here if successful.
        # If an error happens, it automatically ROLLS BACK.
        
    # Context manager automatically CLOSES the session here, freeing up the connection.


if __name__ == "__main__":
    # Example usage: create a new user
    create_user("alice", "alice@example.com")
    print("User created successfully!")