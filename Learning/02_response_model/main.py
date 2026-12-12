from fastapi import FastAPI, status
from schemas import User, UserResponse

app = FastAPI()


@app.get("/user", response_model=UserResponse)
def get_user():
    return {
        "name": "abhi",
        "age": 24,
        "password": "2345"
    }


@app.post("/create_user", status_code=status.HTTP_201_CREATED)
def create_user():
    return {
        "message": "User Created"
    }


@app.get("/get_users")
def get_users():
    return {
        "message": "Creating custom data",
        "data": {
            "name": "abhi",
            "class": "btech"
        }
    }