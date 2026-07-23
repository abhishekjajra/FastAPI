from fastapi import FastAPI,HTTPException
import requests

app=FastAPI()

@app.get("/post")
def get_post():
    url = "https://jsonplaceholder.typicode.com/posts"
    response = requests.get(url)
    return response.json()
    

@app.get("/post/{post_id}")
def get_id(post_id:int):
    url = f"https://jsonplaceholder.typicode.com/posts/{post_id}"
    response= requests.get(url)
    if response.status_code != 200:
        raise HTTPException(status_code=404,detail="Page not found")
    return response.json()