import re

class Email:
  def __init__(self, value: str):
    if not re.match(r"^[\w\.-]+@[\w\.-]+\.\w+$", value):
      raise ValueError("Invalid email format !")
      
    self.value = value
    
    
  def __str__(self):
    return self.value