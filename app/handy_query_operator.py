from pathlib import Path
from sqlalchemy import select
from sqlalchemy.orm import Session
from app.database import SessionLocal
from app.models import User

def get_user_by_like(email: str):
    with SessionLocal() as session:
        # 1. Construct the SQL statement plan
        statement = select(User).where(User.email.iendswith(f"%{email[0]}%"))
        
        # 2. Execute the statement against the database
        result = session.execute(statement)
        
        # 3. Extract the first scalar result (the User object) or None
        user = result.scalar_one_or_none()
        print(f"DEBUG: Executed SQL statement: {statement}")
        print(f"DEBUG: Query result: {user}")
        return user
    
if __name__ == "__main__":
    # Example usage: fetch a user by email
    email_to_find = "alice@example.com"
    user = get_user_by_like(email_to_find)
    if user:
        print(f"Found user: {user.username} with email {user.email}")
    else:
        print(f"No user found with email {email_to_find}")
        