from sqlalchemy.orm import Query

def paginate(query: Query, page: int = 1, size: int = 10):
    total = query.count()
    items = query.offset((page - 1) * size).limit(size).all()
    return total, items


from pydantic import BaseModel
from typing import Generic, List, TypeVar
from pydantic.generics import GenericModel

T = TypeVar("T")  # Generic type

class Pagination(GenericModel, Generic[T]):
    total: int              # total items in the database
    page: int               # current page
    size: int               # items per page
    items: List[T]     