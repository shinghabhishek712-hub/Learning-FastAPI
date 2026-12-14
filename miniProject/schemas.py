
from pydantic import BaseModel

# For creating an expense
class ExpenseCreate(BaseModel):
    title: str
    amount: int
    category: str
    description: str | None = None


# For returning an expense
class ExpenseResponse(BaseModel):
    id: int
    title: str
    amount: int
    category: str
    description: str | None = None

    model_config = {"from_attributes": True}
