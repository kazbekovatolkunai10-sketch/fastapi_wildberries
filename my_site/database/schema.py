from pydantic import BaseModel, EmailStr
from typing import Optional
from .models import StatusChoices
from datetime import date, datetime

class UserProfileInputSchema(BaseModel):
    first_name: str
    last_name: str
    username: str
    email: EmailStr
    password: str
    phone_number: Optional[str]
    age: Optional[int]


class UserProfileOutSchema(BaseModel):
    id: int
    first_name: str
    last_name: str
    username: str
    email: EmailStr
    phone_number: Optional[str]
    age: Optional[int]
    status: StatusChoices
    date_register: date

class UserProfileLoginSchema(BaseModel):
    user_name: str
    password: str


class RefreshTokenSchema(BaseModel):
    id: int
    user_id: int
    token: str
    created_date: datetime


class CategoryInputSchema(BaseModel):
    category_image: str
    category_name:str


class CategoryOutSchema(BaseModel):
    id: int
    category_image: str
    category_name:str


class SubCategoryInputSchema(BaseModel):
    sub_category_name: str
    category_id: int


class SubCategoryOutSchema(BaseModel):
    id: int
    sub_category_name: str
    category_id: int


class ProductInputSchema(BaseModel):
    subcategory_id: int
    product_name: str
    price: int
    article_number: int
    description: str
    video: str
    product_type: bool


class ProductOutSchema(BaseModel):
    id: int
    subcategory_id: int
    product_name: str
    price: int
    article_number: int
    description: str
    video: str
    product_type: bool
    create_date: date


class ProductImageInputSchema(BaseModel):
    image: str


class ProductImageOutSchema(BaseModel):
    id: int
    image: str


class ReviewInputSchema(BaseModel):
    user_id: int
    product_id: int
    comment: str
    stars: int
    created_date: datetime


class ReviewOutSchema(BaseModel):
    id: int
    user_id: int
    product_id: int
    comment: str
    stars: int
    created_date: datetime


