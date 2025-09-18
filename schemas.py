from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple

import re

class Tasks(BaseModel):
    description: Optional[str]=None
    is_completed: Optional[int]=None


class ReadTasks(BaseModel):
    description: Optional[str]=None
    is_completed: Optional[int]=None
    class Config:
        from_attributes = True




class PostTasks(BaseModel):
    description: Optional[str]=None
    is_completed: Optional[int]=None

    class Config:
        from_attributes = True



class PutTasksId(BaseModel):
    id: Optional[int]=None
    description: Optional[str]=None
    is_completed: Optional[int]=None

    class Config:
        from_attributes = True

