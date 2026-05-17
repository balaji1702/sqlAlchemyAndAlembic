from turtle import up
from sqlalchemy import select
from app.database import SessionLocal
from app.models import User
from sqlalchemy import update

def update_username_safely(user_id: int, new_username: str) -> bool:
    with SessionLocal() as session:

        update_stmt = update(User).where(User.id == user_id).values(username=new_username)

        print(f"DEBUG: Constructed UPDATE statement: {update_stmt}")

        session.execute(update_stmt)
        session.commit()


update_username_safely(1, "alice")
        
