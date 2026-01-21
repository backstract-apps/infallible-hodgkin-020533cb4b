from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple

import re

class User(BaseModel):
    name: Optional[str]=None
    age: Optional[int]=None
    address: Optional[str]=None
    phone: Optional[int]=None


class ReadUser(BaseModel):
    name: Optional[str]=None
    age: Optional[int]=None
    address: Optional[str]=None
    phone: Optional[int]=None
    class Config:
        from_attributes = True


class Students(BaseModel):
    name: Optional[str]=None
    email: Optional[str]=None


class ReadStudents(BaseModel):
    name: Optional[str]=None
    email: Optional[str]=None
    class Config:
        from_attributes = True




class PutUserId(BaseModel):
    id: int = Field(...)
    name: Optional[str]=None
    age: Optional[int]=None
    address: Optional[str]=None
    phone: Optional[int]=None

    class Config:
        from_attributes = True



class PostUser(BaseModel):
    name: Optional[str]=None
    age: Optional[int]=None
    address: Optional[str]=None
    phone: Optional[int]=None

    class Config:
        from_attributes = True



class PostStudentsCreate(BaseModel):
    name: str = Field(..., max_length=100)
    email: str = Field(..., max_length=100)

    class Config:
        from_attributes = True



# Query Parameter Validation Schemas

class GetUserIdQueryParams(BaseModel):
    """Query parameter validation for get_user_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteUserIdQueryParams(BaseModel):
    """Query parameter validation for delete_user_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True
