from dataclasses import dataclass
from uuid import UUID, uuid4

@dataclass
class User:
  id: UUID 
  name: str
  email: str
  hashed_password: str
  role: str
  
  @staticmethod
  def create(name: str, email: str, hashed_password: str, role: str = "ANALYST") -> "User":
    return User(
      id=uuid4(),
      name=name,
      email=email,
      hashed_password=hashed_password,
      role=role,
    )

