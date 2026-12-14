from fastapi import FastAPI, HTTPException,Depends,Header
from jose import jwt
from datetime import datetime,timedelta,timezone

app=FastAPI()
SECERT_KEY="mysecret"

ALGORITHM="HS256"
#create token
def create_token(data:dict):
    to_encode=data.copy()
    expire=datetime.now(timezone.utc) + timedelta(minutes=30)
    to_encode.update({
        "exp":expire
    })

    token=jwt.encode(to_encode,SECERT_KEY,algorithm=ALGORITHM)
    return token


@app.post("/login")
def login(username:str,password:str):
    if username!="admin" or password!="12345":
        raise HTTPException(
            status_code=404,
            detail='invalid username and password'
        )
    token=create_token({
        "sub":username
    })
    return{
        "access_token":token
    }

#Token Varify
def varify_token(token:str=Header(None)):
    try:
        payload=jwt.decode(token,SECERT_KEY,algorithms=[ALGORITHM])
        return payload
    except:
        raise HTTPException(
            status_code=401,
            detail="Invalid or expired token"
        )

#procted Routed

@app.get("/secure")
def secure_data(user=Depends(varify_token)):
    return{
        "messessage":"Secure data Accessed",
        "user":user
    }