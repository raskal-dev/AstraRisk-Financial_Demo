from uuid import uuid4

from sqlalchemy import String
from sqlalchemy.orm import Mapped
from sqlalchemy.orm import mapped_column

from src.infrastructure.database.base import Base

class UserModel(Base):
  __tablename__ = "users"
  
  id: Mapped[str] = mapped_column(
    String,
    primary_key=True,
    default=lambda: str(uuid4()),
  )
  
  name: Mapped[str] = mapped_column(
    String,
    nullable=False,
  )
  
  email: Mapped[str] = mapped_column(
    String,
    nullable=False,
    unique=True,
    index=True,
  )
  
  hashed_password: Mapped[str] = mapped_column(
    String,
  )
  
  role: Mapped[str] = mapped_column(
    String,
  )
  
  