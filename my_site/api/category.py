from my_site.database.models import Category
from my_site.database.schema import CategoryInputSchema, CategoryOutSchema
from my_site.database.db import SessionLocal
from sqlalchemy.orm import Session
from fastapi import APIRouter, HTTPException, Depends
from typing import List


category_router = APIRouter(prefix='/category', tags=['Category CRUD'])


async def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@category_router.post('/', response_model=CategoryOutSchema)
async def create_category(category: CategoryInputSchema,
                          db: Session = Depends(get_db)):
    category_db = Category(**category.dict())
    db.add(category_db)
    db.commit()
    db.refresh(category_db)
    return category_db


@category_router.get('/', response_model=List[CategoryOutSchema])
async def list_category(db: Session = Depends(get_db)):
    return db.query(Category).all()


@category_router.get('/{category_id}', response_model=CategoryOutSchema)
async def detail_category(category_id: int,
                          db: Session = Depends(get_db)):
    category = db.query(Category).filter(Category.id==category_id).first()

    if not category:
        raise HTTPException(detail='Мындай категори жок', status_code=400)
    return category


@category_router.put('/{category_id}', response_model=dict)
async def update_category(category_id: int,
                          category: CategoryInputSchema,
                          db: Session = Depends(get_db)):
    category_db = db.query(Category).filter(Category.id == category_id).first()

    if not category_db:
        raise HTTPException(detail='Мындай категори жок', status_code=400)


    db.commit()
    db.refresh(category_db)
    return {'message': 'категори озгорулду'}


@category_router.delete('/{category_id}', response_model=dict)
async def delete_category(category_id: int,
                          db: Session = Depends(get_db)):
    category_db = db.query(Category).filter(Category.id == category_id).first()

    if not category_db:
        raise HTTPException(detail='Мындай категори жок', status_code=400)


    db.delete(category_db)
    db.commit()
    return {'message': 'Категори удалить болду'}


