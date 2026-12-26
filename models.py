
from pydantic import BaseModel, Field, EmailStr


# Information about one food item
class OrderItem(BaseModel):
    item_name: str
    quantity: int = Field(gt=0)


# Complete customer order
class OrderRequest(BaseModel):
    name: str
    email: EmailStr
    address: str
    items: list[OrderItem]
