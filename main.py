from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def home():
    return {"Hello haramkhoro"}

# about page 
@app.get("/about")
def about():
    return{"this is about page "}

# user page
@app.get("/User")
def User():
    return{"User1:Abhi,User2:ram,user3:shyam"}