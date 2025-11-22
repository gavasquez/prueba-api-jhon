from pydantic import BaseModel
from typing import Optional
from uuid import UUID, uuid4

class Post(BaseModel):
    id: Optional[UUID] = None
    title: str
    body: str
    userId: int

    def __init__(self, **data):
        if 'id' not in data:
            data['id'] = uuid4()
        super().__init__(**data)
