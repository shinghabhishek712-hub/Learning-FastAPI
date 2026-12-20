from fastapi import FastAPI

from fastapi .middleware.cors import CORSMiddleware
# from dotenv import load_dotenv
from config import settings
import os

app=FastAPI()
# load_dotenv()

origins=settings.origins

# secret_key=os.getenv("Secret_key")
# DB_url=os.getenv("DB_URL")
#allowed origins (front-end URL)

origins={
    "http://localhost:5173"
}

app.add_middleware(
    CORSMiddleware,
    allow_origin=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"]
)

@app.get("/")
def home():
    return{
        "message":"CORS ENABLE APIs"
    }