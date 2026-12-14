
from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session

from database import engine, get_db, Base
from model import Expe_field
from schemas import ExpenseCreate, ExpenseResponse

Base.metadata.create_all(bind=engine)

app = FastAPI()


# GET ALL EXPENSES
@app.get("/", response_model=list[ExpenseResponse])
def get_all(db: Session = Depends(get_db)):
    expenses = db.query(Expe_field).all()
    return expenses


# GET SINGLE EXPENSE
@app.get("/expense/{exp_id}", response_model=ExpenseResponse)
def get_expense(exp_id: int, db: Session = Depends(get_db)):
    expense = db.query(Expe_field).filter(
        Expe_field.id == exp_id
    ).first()

    if not expense:
        raise HTTPException(status_code=404, detail="Expense not found")

    return expense


# CREATE EXPENSE
@app.post("/expense", response_model=ExpenseResponse, status_code=201)
def add_expense(data: ExpenseCreate, db: Session = Depends(get_db)):
    expense = Expe_field(**data.model_dump())

    db.add(expense)
    db.commit()
    db.refresh(expense)

    return expense


# UPDATE EXPENSE
@app.put("/expense/{exp_id}", response_model=ExpenseResponse)
def update_expense(
    exp_id: int,
    amount: int,
    db: Session = Depends(get_db)
):
    expense = db.query(Expe_field).filter(
        Expe_field.id == exp_id
    ).first()

    if not expense:
        raise HTTPException(status_code=404, detail="Expense not found")

    expense.amount = amount

    db.commit()
    db.refresh(expense)

    return expense


# DELETE EXPENSE
@app.delete("/expense/{exp_id}")
def delete_exp(exp_id: int, db: Session = Depends(get_db)):
    expense = db.query(Expe_field).filter(
        Expe_field.id == exp_id
    ).first()

    if not expense:
        raise HTTPException(status_code=404, detail="Expense not found")

    db.delete(expense)
    db.commit()

    return {"message": "Expense deleted successfully"}
