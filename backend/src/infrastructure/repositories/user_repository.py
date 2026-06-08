from uuid import UUID

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from src.domain.user.entities.user import User
from src.domain.user.repositories.user_repository import UserRepository

from src.infrastructure.database.models.user_model import UserModel

class SQLAlchemyUserRepository(UserRepository):
  
  def __init__(self, session: AsyncSession):
    self.session = session
    
  async def save(
    self,
    user: User,
  ) -> User:
    
    user_model = UserModel(
      id = str(user.id),
      name = user.name,
      email = user.email,
      hashed_password = user.hashed_password,
      role = user.role,
    )
    
    self.session.add(user_model)
    
    await self.session.commit()
    
    return user
  
  async def get_by_id(
    self,
    user_id: UUID,
  ) -> User | None:
    
    stmt = select(UserModel).where(
      UserModel.id == str(user_id)
    )
    
    result = await self.session.execute(
      stmt
    )
    
    model = result.scalar_one_or_none()
    
    if not model:
      return None
    
    return User(
      id = UUID(model.id),
      name = model.name,
      email = model.email,
      hasher_password = model.hashed_password,
      role = model.role,
    )
    
  async def get_by_email(
    self,
    email: str,
  ) -> User | None:
    
    stmt = select(UserModel).where(
      UserModel.email == email
    )
    
    result = await self.session.execute(
      stmt
    )
    
    model = result.scalar_one_or_none()
    
    if not model:
      return None
    
    return User(
      id = UUID(model.id),
      name = model.name,
      email = model.email,
      hasher_password = model.hashed_password,
      role = model.role,
    )