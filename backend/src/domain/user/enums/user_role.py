from enum import Enum

class UserRole(str, Enum):
  ANALYST = "ANALYST"
  ADMIN = "ADMIN"
  RECOVERY_AGENT = "RECOVERY_AGENT"