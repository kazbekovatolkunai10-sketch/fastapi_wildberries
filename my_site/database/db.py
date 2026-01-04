from sqlalchemy.orm import sessionmaker
from sqlalchemy.engine import  create_engine
from sqlalchemy.ext.declarative import declarative_base

DB_URL = 'postgresql://postgres:admin@localhost/fastapi_wildberries'
engine = create_engine(DB_URL)

SessionLocal = sessionmaker(bind=engine)

Base = declarative_base()