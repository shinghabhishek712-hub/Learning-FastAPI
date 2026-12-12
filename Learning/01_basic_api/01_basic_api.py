from fastapi import FastAPI

app = FastAPI()


@app.get("/")
def home():
    return {
        "message": "Welcome to my FastAPI learning journey!",
        "status": "success"
    }


@app.get("/about")
def about():
    return {
        "name": "FastAPI Learning",
        "description": "Learning backend development with FastAPI"
    }


@app.get("/hello/{name}")
def hello(name: str):
    return {
        "message": f"Hello, {name}!"
    }