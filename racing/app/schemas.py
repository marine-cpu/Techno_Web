from pydantic import BaseModel, ConfigDict, Field, AwareDatetime
from datetime import date
from decimal import Decimal

class HorseCreate(BaseModel):
    name: str=Field(min_length=1,max_length=100)
    age: int= Field(gt=0)

class HorseUpdate(BaseModel):
    name: str |None= Field(default=None,min_length=1,max_length=100)
    age: int |None = Field(default=None, gt=0)

class HorseRead(BaseModel):
    model_config=ConfigDict(from_attributes=True)
    id: int
    name:str
    age:int

class RacecourseRead(BaseModel):
    model_config=ConfigDict(from_attributes=True)   
    id: int
    name:str
    city:str

class RaceCreate(BaseModel):
    name:str
    racecourse_id:int
    scheduled_at:AwareDatetime

class RaceRead(BaseModel):
    model_config=ConfigDict(from_attributes=True)
    id: int
    name:str
    racecourse_id:int
    scheduled_at: AwareDatetime
    status:str

class RegistrationCreate(BaseModel):
    horse_id:int
    odds:Decimal=Field(gt=1,le=100,decimal_places=2)

class RegistrationRead(BaseModel):
    id:int
    race_id:int
    horse_id:int
    horse_name:str
    odds:Decimal

class ApiResponse[T](BaseModel):
    success: bool = True
    data: T | None = None
    message: str | None = None

class ApiError(BaseModel):
    success: bool = False
    error: str



