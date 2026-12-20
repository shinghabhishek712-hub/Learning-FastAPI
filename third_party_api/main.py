# import requests
# response=requests.get("https://jsonplaceholder.typicode.com/users")
# data=response.json()
# print(data[:2])

from fastapi import FastAPI,HTTPException

import requests
app=FastAPI()

@app.get('/posts')
def get_posts():
    url="https://jsonplaceholder.typicode.com/users"
    response=requests.get(url)
    return response.json()

@app.get('/posts/{user_id}')
def get_single(user_id:int):
    url=f"https://jsonplaceholder.typicode.com/users/{user_id}"
    response=requests.get(url)

    if response.status_code!=200:
        raise HTTPException(status_code=404,detail="not found")
    return response.json()
