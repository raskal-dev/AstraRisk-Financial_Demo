from abc import ABC, abstractmethod

class PasswordHasher(ABC):
  
  @abstractmethod
  def hash(self, password: str) -> str:
    pass
  
  @abstractmethod
  def verify(serl, plain_password: str, hashed_password: str) -> bool:
    pass
  