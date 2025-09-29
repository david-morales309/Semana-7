from sqlalchemy import Column, String, Integer, Index
from sqlalchemy.ext.declarative import declarative_base

Base = declarative_base()

class User(Base):
    __tablename__ = "users"
    id = Column(Integer, primary_key=True, index=True)
    username = Column(String, unique=True, index=True)
    email = Column(String, unique=True, index=True)
    profile_type = Column(String, index=True, default="C")

    __table_args__ = (
        Index('ix_user_profile_type', 'profile_type'),
    )
