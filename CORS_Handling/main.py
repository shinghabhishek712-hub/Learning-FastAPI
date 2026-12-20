from fastapi import FastAPI

from fastapi .middleware.cors import CORSMiddleware

app=FastAPI()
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