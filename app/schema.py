from datetime import date
<<<<<<< HEAD
from pydantic import BaseModel,Field, EmailStr
=======
from pydantic import BaseModel,Field
>>>>>>> 4cf1913d9d2e95db3f334166bb01ab4ce42d4ec6
from typing import Optional, Literal

class Services(BaseModel):
     id:int
     service_id:str
     customer_name:str = Field(..., min_length=3, max_length=20)
     customer_contact:str= Field(..., min_length=10,max_length=  10)
     vehicle_number:str= Field(..., min_length=5, max_length=10)
     vehicle_model:str= Field(..., min_length=3, max_length=20)
     service_type:str= Field(..., min_length=3, max_length=20)
     service_date:date = Field(...)
     service_cost:float = Field(..., gt=100)
     mechanic_name:str= Field(..., min_length=3, max_length=20)
     service_status: Literal["pending", "completed", "in progress"]

     # @field_validator("customer_name")
     # @classmethod
     # def validation(cls,value):
     #      if len(value)<3:
     #           raise ValueError("The minimum length should be more than 3")
          
          # return value

class ServicePatch(BaseModel):
    service_id: Optional[str] = None
    customer_name: Optional[str] = None
    customer_contact: Optional[str] = None
    vehicle_number: Optional[str] = None
    vehicle_model: Optional[str] = None
    service_type: Optional[str] = None
    service_date: Optional[date] = None
    service_cost: Optional[float] = None
    mechanic_name: Optional[str] = None
    service_status: Optional[Literal["pending", "completed", "in progress"]] = None
    
    
    
    
<<<<<<< HEAD
class UserCreate(BaseModel):
     name: str
     email:EmailStr
     password:str

class UserLogin(BaseModel):
     email:EmailStr
     password:str


class UserResponse(BaseModel):
     id:int
     name:str
     email:EmailStr
     # role:Literal['user','admin']
     role:str
     is_active:bool
     class Config:
        from_attributes = True
        
        
        
        
class Token(BaseModel):
    access_token: str
    token_type: str
        
        
class TokData(BaseModel):
     email:EmailStr
     
=======
>>>>>>> 4cf1913d9d2e95db3f334166bb01ab4ce42d4ec6
