from src.application.dto.user_dto import RegisterUserDTO
from src.application.services.password_hasher import PasswordHasher

from src.domain.user.entities.user import User
from src.domain.user.repositories.user_repository import UserRepository

class RegisterUserUseCase:
  
  def __init__(self, user_repository: UserRepository, password_hasher: PasswordHasher):
    
    self.user_repository = user_repository
    self.password_hasher = password_hasher
    
  
  async def execute(self, dto: RegisterUserDTO) -> User:
    
    existing_user = await self.user_repository.get_by_email(dto.email)
    
    if existing_user:
      raise ValueError("User alredy exists with this email !")
    
    hashed_password = self.password_hasher.hash(dto.password)
    
    user = User.create(
      email = dto.email,
      hashed_password = hashed_password,
    )
    
    return await self.user_repository.save(user)