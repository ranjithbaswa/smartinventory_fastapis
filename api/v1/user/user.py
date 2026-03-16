from pydantic import  BaseModel,EmailStr, Field, field_validator
from typing import Optional, List
from datetime import datetime,time

class UserCreateRequest(BaseModel):
  first_name :str = Field(
    ...,
    min_length=2,
    max_length=50,
    description="First name of the user"
  )
  last_name : str = Field(
    ...,
    min_length=2,
    max_length=50,
    description="First name of the user"
  )
  phone : str = Field(
    ...,
    min_length=6,
    max_length=15,
    description="Phone number of the user"
  )
  house_number: int = Field(
    ...,
    min_length=5,
    max_length=10,
    description="Address of the user"
  )
  zip_code: int = Field(
    ...,
    min_length=5,
    max_length=10,
    description="Zip code of the user"
  )
  street: str = Field(
    ...,
    min_length=5,
    max_length=40,
    description="Street of the user"
  )
  city: str = Field(
    ...,
    min_length=5,
    max_length=40,
    description="City of the user"
  )
  country:str = Field(
    ...,
    min_length=5,
    max_length=40,
    description="Country of the user"
  )
  hobbies: Optional[List[str]] = Field(
    default=None, # Not required, defaults to None
  )
  description: Optional[str] = Field(
      default=None, # Not required, defaults to None
      min_length=5,
      max_length=40,
      description="Description of the user"
  )
  