from dataclass import dataclass

@dataclass
class RegisterUserDTO:
  name: str
  email: str
  password: str