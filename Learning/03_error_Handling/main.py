from fastapi import FastAPI, HTTPException, Request
from fastapi.responses import JSONResponse

app = FastAPI()


# 1. HTTP Exception Handling
@app.get("/user/{user_id}")
def get_user(user_id: int):

    if user_id != 1:
        raise HTTPException(
            status_code=404,
            detail="User not found"
        )

    return {
        "id": user_id,
        "name": "abhi"
    }


# 2. Custom Exception Class
class UserNotFoundException(Exception):

    def __init__(self, name: str):
        self.name = name


# 3. Custom Exception Handler
@app.exception_handler(UserNotFoundException)
def user_not_found_handler(
    request: Request,
    exc: UserNotFoundException
):
    return JSONResponse(
        status_code=404,
        content={
            "status": "error",
            "message": f"User {exc.name} not found"
        }
    )


# 4. Raise Custom Exception
@app.get("/users/{name}")
def get_user_by_name(name: str):

    if name != "mohit":
        raise UserNotFoundException(name)

    return {
        "name": name
    }