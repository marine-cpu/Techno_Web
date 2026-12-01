from pydantic import BaseModel, ConfigDict, Field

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

