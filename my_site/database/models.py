from sqlalchemy import Boolean, DateTime
from .db import Base
from sqlalchemy.orm import Mapped, mapped_column, relationship
from sqlalchemy import Integer, String, Enum, Date, ForeignKey
from sqlalchemy import Text
from typing import Optional, List
from enum import Enum as PyEnum
from datetime import date, datetime


class StatusChoices(str, PyEnum):
    gold = 'gold'
    silver = 'silver'
    bronze = 'bronze'
    simple = 'simple'


class UserProfile(Base):
    __tablename__ = 'users'

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    first_name: Mapped[str] = mapped_column(String(30))
    last_name: Mapped[str] = mapped_column(String(50))
    username: Mapped[str] = mapped_column(String(50), unique=True)
    email: Mapped[str] = mapped_column(String, unique=True)
    password: Mapped[str] = mapped_column(String)
    phone_number: Mapped[Optional[str]] = mapped_column(String, nullable=True)
    age: Mapped[Optional[int]] = mapped_column(Integer, nullable=True)
    status: Mapped[StatusChoices] = mapped_column(Enum(StatusChoices), default=StatusChoices.simple)
    date_register: Mapped[date] = mapped_column(Date, default=date.today)

    review:Mapped[List['Review']] = relationship(back_populates='user',
                                                  cascade='all, delete-orphan')
    token_user: Mapped[List['RefreshToken']] = relationship(back_populates='token_user')

    def __str__(self):
        return f'{self.first_name}, {self.last_name}'


class RefreshToken(Base):
    __tablename__ = 'refresh token'

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    user_id: Mapped[int] = mapped_column(ForeignKey('users.id'))
    token: Mapped[str] = mapped_column(String)
    create_date: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)

    token_user: Mapped[UserProfile] = relationship(back_populates='token_user')

    def __repr__(self):
        return f'{self.id}'


class Category(Base):
    __tablename__ = 'category'

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    category_image: Mapped[str] = mapped_column(String)
    category_name: Mapped[str] = mapped_column(String(20), unique=True)

    subcategories: Mapped[List['SubCategory']] = relationship('SubCategory',
                                                              back_populates='category',
                                                              cascade='all, delete-orphan')

    def __repr__(self):
        return self.category_name


class SubCategory(Base):
    __tablename__ = 'subcategory'

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    sub_category_name: Mapped[str] = mapped_column(String(50))
    category_id: Mapped[int] = mapped_column(ForeignKey('category.id'))

    category: Mapped[Category] = relationship(Category, back_populates='subcategories')
    products: Mapped[List['Product']] = relationship(back_populates='subcategory',
                                                     cascade='all, delete-orphan')

    def __str__(self):
        return self.sub_category_name


class Product(Base):
    __tablename__ = 'product'

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    subcategory_id: Mapped[int] = mapped_column(ForeignKey('subcategory.id'))
    product_name: Mapped[str] = mapped_column(String(50))
    price: Mapped[int] = mapped_column(Integer)
    article_number: Mapped[int] = mapped_column(Integer, unique=True)
    description: Mapped[str] = mapped_column(Text)
    video: Mapped[Optional[str]] = mapped_column(String, nullable=True)
    product_type: Mapped[bool] = mapped_column(Boolean)
    create_date: Mapped[date] = mapped_column(Date, default=date.today)

    subcategory: Mapped[SubCategory] = relationship(SubCategory, back_populates='products')
    image: Mapped[List['ProductImage']] = relationship(back_populates='product',
                                                       cascade='all, delete-orphan')
    product_review: Mapped[List['Review']] = relationship(back_populates='product_class',
                                                          cascade='all, delete-orphan')

    def __str__(self):
        return self.product_name


class ProductImage(Base):
    __tablename__ = 'product_image'

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    image: Mapped[str] = mapped_column(String)

    product_id: Mapped[int] = mapped_column(ForeignKey('product.id'))
    product: Mapped[Product] = relationship(Product, back_populates='image')

    def __str__(self):
        return self.Product.product_name


class Review(Base):
    __tablename__ = 'review'

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    user_id: Mapped[int] = mapped_column(ForeignKey('users.id'))
    product_id: Mapped[int] = mapped_column(ForeignKey('product.id'))
    comment: Mapped[str] = mapped_column(Text)
    stars: Mapped[int] = mapped_column(Integer)
    created_date: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)

    user: Mapped[UserProfile] = relationship(UserProfile, back_populates='review')
    product_class: Mapped[Product] = relationship(Product, back_populates='product_review')

    def __str__(self):
        return self.UserProfile.first_name




