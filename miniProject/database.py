from sqlalchemy import create_engine,Column,Integer,String,Boolean
from sqlalchemy.orm import Session,sessionmaker,declarative_base


DATABASE_URL='sqlite:///./test.db'
engine=create_engine(
    DATABASE_URL,
    connect_args={"check_same_thread":False}

)

SessionLocal=sessionmaker(bind=engine)
Base=declarative_base()


def get_db():
    db=SessionLocal()
    try:
        yield db
    finally:
        db.close()