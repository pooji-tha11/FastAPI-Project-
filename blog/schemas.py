from pydantic import BaseModel, ConfigDict
from typing import List, Optional

class Blog(BaseModel):
    title : str
    body : str
    model_config = ConfigDict(from_attributes = True)


class User(BaseModel):
    name : str
    email : str
    password : str
    
class showUser(BaseModel):
    name : str
    email : str
    blogs : List[Blog] = []
    model_config = ConfigDict(from_attributes = True)


class showBlog(Blog):
    title : str
    body : str
    creator : Optional[showUser] = None

    model_config = ConfigDict(from_attributes = True)