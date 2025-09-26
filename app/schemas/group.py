from pydantic import BaseModel
from typing import List,Optional


class Duration(BaseModel):
      type:str
      day:int

class MediceneCreate(BaseModel):
    name: str
    duration: Duration
    instruction :Optional[str]=None
    group_id:int



class GroupCreate(BaseModel): 
     name:str
     medicines:List[MediceneCreate]


class GroupResponse(GroupCreate):
     id:int
     class Config:
        orm_mode = True
