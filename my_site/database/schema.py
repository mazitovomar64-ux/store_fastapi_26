from pydantic import BaseModel, EmailStr
from .models import StatusChoices
from datetime import date,datetime
from typing import Optional



class UserProfileOutSchema(BaseModel):
    id: int
    username: str
    first_name: str
    last_name: str
    email: EmailStr
    password: str
    age: Optional[int]
    phone_number: Optional[str]
    avatar: Optional[str]
    status: StatusChoices
    created_date: date



class UserProfileListSchema(BaseModel):
    id: int
    username: str
    avatar: Optional[str]
    status: StatusChoices


class UserLoginSchema(BaseModel):
    login: str
    password: str



class UserProfileInputSchema(BaseModel):
    username: str
    first_name: str
    last_name: str
    email: EmailStr
    password: str
    age: Optional[int]
    phone_number: Optional[str]
    avatar: Optional[str]
    status: StatusChoices



class CategoryOutSchema(BaseModel):
    id: int
    category_image: str
    category_name: str


class CategoryInputSchema(BaseModel):
    category_image: str
    category_name: str


class SubCategoryOutSchema(BaseModel):
    id: int
    subcategory_name: str
    category_id: int


class SubCategoryInputSchema(BaseModel):
    subcategory_name: str
    category_id: int


class ProductOutSchema(BaseModel):
    id: int
    product_name: str
    price: int
    article: int
    description: Optional[str]
    subcategory_id: int
    product_video: Optional[str]
    created_date: datetime


class ProductInputSchema(BaseModel):
    product_name: str
    price: int
    article: int
    subcategory_id: int
    description: Optional[str]
    product_video: Optional[str]




class ProductImageOutSchema(BaseModel):
    id: int
    product_id: int
    image: str


class ProductImageInputSchema(BaseModel):
    product_id: int
    image: str


class ReviewOutSchema(BaseModel):
    id: int
    user_id: int
    product_id: int
    rating: int
    text: str
    created_date: datetime


class ReviewInputSchema(BaseModel):
    user_id: int
    product_id: int
    rating: int
    text: str

