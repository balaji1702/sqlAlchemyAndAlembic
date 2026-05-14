from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, DeclarativeBase

# In production, this would come from an environment variable!
DATABASE_URL = "postgresql://user:password@localhost:5432/learning_db"

# The engine is the core interface to the DB
engine = create_engine(DATABASE_URL, echo=True) # echo=True logs all SQL!

# This is our factory for creating database sessions
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

# The base class all our models will inherit from
class Base(DeclarativeBase):
    pass


