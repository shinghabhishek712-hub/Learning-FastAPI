from sqlalchemy import create_engine,Column,Integer,String,Boolean
from sqlalchemy.orm import sessionmaker,declarative_base,Session
from fastapi import FastAPI ,Depends,HTTPException

app=FastAPI()

#1.Database URL
DATABASE_URL='sqlite:///./test.db'

#2. Engine
engine=create_engine(
    DATABASE_URL,
    connect_args={"check_same_thread":False}


)
#Session factory
SessionLocal=sessionmaker(bind=engine)

#Base class
Base=declarative_base()

#Database model

class Todo(Base):
    __tablename__="todos"

    id=Column(Integer,primary_key=True,index=True)
    title=Column(String)
    completed=Column(Boolean,default=False)

#6 Create database tables
Base.metadata.create_all(bind=engine)

#Database dependency


def get_db():
    db=SessionLocal()
    try:
        yield db
    finally:
        db.close()
#home endpoint
# @app.get("/")
# def home(db:Session=Depends(get_db)):
#     return{
#         "message":"DB connection setup complete"
#     }


#Crud api
@app.post("/todos")
def create_todo(title:str,db:Session=Depends(get_db)):
    todo=Todo(title=title,completed=False)
    db.add(todo)
    db.commit()
    db.refresh(todo)

    return {
    "message": "Todo Created",
    "data": {
        "id": todo.id,
        "title": todo.title,
        "completed": todo.completed
    }
}
# @app.post("/todos")
# def create_todo(
#     title: str,
#     description: str,
#     completed: bool = False,
#     db: Session = Depends(get_db)
# ):

#     todo = Todo(
#         title=title,
#         description=description,
#         completed=completed
#     )

#     db.add(todo)
#     db.commit()
#     db.refresh(todo)

#     return {
#         "message": "Todo Created",
#         "data": {
#             "id": todo.id,
#             "title": todo.title,
#             "description": todo.description,
#             "completed": todo.completed,
#             "created_at": todo.created_at
#         }
#     }

#READ ALL DATA 
@app.get("/todos")
def get_todos(db:Session=Depends(get_db)):
    todos=db.query(Todo).all()

    return{
        "total":len(todos),
        "data":todos
    }

#READ DATA BASED ON ID
@app.get("/todos/{todo_id}")
def get_todo(todo_id:int,db:Session=Depends(get_db)):
    todo=db.query(Todo).filter(Todo.id==todo_id).first()

    if not todo:
        raise HTTPException(status_code=404,detail="Todo not found")

    return todo

#Update data 
@app.put("/todos/{todo_id}")
def update_todo(todo_id: int, title: str, db: Session = Depends(get_db)):

    todo = db.query(Todo).filter(Todo.id == todo_id).first()

    if not todo:
        raise HTTPException(status_code=404, detail="Todo not found")

    todo.title = title

    db.commit()
    db.refresh(todo)

    return {
        "id": todo.id,
        "title": todo.title,
        "completed": todo.completed
    }

@app.delete("/todos/{todo_id}")
def delete_todo(todo_id:int,db:Session=Depends(get_db)):
    todo=db.query(Todo).filter(Todo.id==todo_id).first()

    if not todo:
        raise HTTPException(status_code=404,detial="todo not found")

    db.delete(todo)
    db.commit()
    return{
        "message":"TODO Deleted"
    }
    
