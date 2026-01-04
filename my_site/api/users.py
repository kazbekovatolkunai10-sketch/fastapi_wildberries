from typing import List
from fastapi import APIRouter, HTTPException, Depends
from my_site.database.models import UserProfile
from my_site.database.schema import UserProfileInputSchema, UserProfileOutSchema
from my_site.database.db import SessionLocal
from sqlalchemy.orm import Session


user_router = APIRouter(prefix='/user', tags=['UserProfile '])

async def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@user_router.get('/', response_model=List[UserProfileOutSchema])
async def list_user(db: Session = Depends(get_db)):
    return db.query(UserProfile).all()


@user_router.get('/{user_id}', response_model=UserProfileOutSchema)
async def detail_user(user_id: int,
                      db: Session = Depends(get_db)):
    user_db = db.query(UserProfile).filter(UserProfile.id==user_id).first()

    if not user_db:
        raise HTTPException(detail='Мындай маалымат жок', status_code=400)
    return user_db


@user_router.put('/{user_id}', response_model=dict)
def update_user(
    user_id: int,
    user: UserProfileInputSchema,
    db: Session = Depends(get_db)):
    user_db = db.query(UserProfile).filter(UserProfile.id == user_id).first()

    if not user_db:
        raise HTTPException(status_code=404, detail='Мындай профил жок')

    for user_key, user_value in user.dict().items():
        setattr(user_db, user_key, user_value)

    db.commit()
    db.refresh(user_db)

    return {'message': 'профиль озгорулду'}


@user_router.delete('/{user_id}', response_model=dict)
async def delete_user(user_id: int,
                      user: UserProfileInputSchema,
                      db: Session = Depends(get_db)):
    user_db = db.query(UserProfile).filter(UserProfile.id == user_id).first()

    if not user_db:
        raise HTTPException(detail='Мындай профиль жок', status_code=400)

    for user_key, user_value in user.dict().items():
        setattr(user_db, user_key, user_value)

    db.commit()
    db.refresh(user_db)
    return {'message': 'профиль удалить болду'}






