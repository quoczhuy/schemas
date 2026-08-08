from pydantic import BaseModel, ConfigDict
from typing import Optional

# 1. Schema cho API tạo sách mới (POST)
class BookCreateSchema(BaseModel):
    title: str
    author: str
    price: float
    quantity: Optional[int] = 0

# 2. Schema cho API cập nhật sách (PUT)
# Dùng Optional để người dùng có thể chỉ cập nhật 1 vài trường nhất định
class BookUpdateSchema(BaseModel):
    title: Optional[str] = None
    author: Optional[str] = None
    price: Optional[float] = None
    quantity: Optional[int] = None

# 3. Schema cho API trả về dữ liệu (Response)
class BookResponseSchema(BaseModel):
    id: int
    title: str
    author: str
    price: float
    quantity: int

    # ConfigDict(from_attributes=True) giúp Pydantic tự động đọc dữ liệu 
    # từ SQLAlchemy model object sang Pydantic schema
    model_config = ConfigDict(from_attributes=True)