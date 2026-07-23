from fastapi import FastAPI

app = FastAPI()

########## Path parameters #############

@app.get("/") #-----> this is path 
def home():
    return {"message":"Hello haramkhoro"}

# about page 
@app.get("/about")
def about():
    return{"this is about page "}

# user page
#@app.get("/User")
#def User():
#    return{"User1:Abhi,User2:ram,user3:shyam"}

#user id (dynamic route)
#@app.get("/User/{User_id}")
#def get_user(User_id:int):
#    return {"User id ": User_id }


####### Query parameters #######

@app.get("/product")
def get_product(name: str = None):    # for show null use None(optional query params)
    return {
        "product":name
    }
@app.get("/game")
def get_game(name:str = "GTA Vice City"):   # for show default value
    return {"game":name}

@app.get("/age")
def get_age(age: int= 18):
    if age < 18:
        return{"message":"under age"}
    else:
        return{"age":age}
    
@app.get("/items")             
def get_items(name: str = None,price: int = 0):   ## Multiple Query params 
    return{"name":name,
           "Price":price}


#============REQUEST BODY ================

#@app.post("/User")
#def create_user(user=str,age=int):     # simple post (create data) code
#    return{"user":user,"Age":age}
#@app.post("/User")
#def create_user(user:dict):     # post (create data) code in dict 
#    return{"Message":"user created",
#           "data":user}
from pydantic import BaseModel
#class user(BaseModel):           # pydantic model define data format 
#    name:str
#    age:int
#@app.post("/user")
#def user_create(User:user):
#    return{"message":"user created",
#           "data":User}

#===================PYDANTIC MODEL========================
#class Address(BaseModel):
#    city:str
#    pincode:int
#
#class User(BaseModel):
#    name:str
#    Age:int
#    Address:Address
#
#@app.post("/info")
#def get_info(info:User):    # Nested model (we use address class then use it int user class and then both in info function)
#    return info

#=================CRUD Operation======================
todos=[]
class Todo(BaseModel):
    id:int
    title:str
    completed:bool
@app.post("/todos")
def create_todo(todo:Todo):         # create api
    todos.append(todo)
    return{"message":"Todo created",
           "data":todo}

@app.get("/todos")
def get_todo():
    return todos

@app.get("/todos/{todo_id}")          # read api (read any specific api)
def get_id(todo_id:int):
    for todo in todos:
         
         if todo.id == todo_id:
            return todo
    return {"error":"not found"}

@app.put("/todos")
def update_todo(update:Todo,todo_id:int):      # Update API 
    for index,todo in enumerate(todos):
        if todo.id == todo_id:
            todos[index] = update
            return {"message":"updated",
                    "data":update}
    return {"error":"not found todo"}

@app.delete("/todos/{todo_id}")
def del_todo(todo_id:int):
    for index,todo in enumerate(todos):

        if todo.id == todo_id:
            todos.pop(index)
            return{"message":"deleted"}
    return{"error":"todo not found"}

############ PATH + QUERY + BODY COMBO ###############
#users=[]
#class User(BaseModel):
#    name:str
#    age:int

#@app.post("/User")
#def create_user(user:User):
#    users.append(user)
#    return{"message":"user created",
#           "data":user}
#@app.get("/User")
#def get_user():
#    return users
#
#@app.put("/User/{user_id}")
#def update_user(user:User,user_id:int,notify:bool =False):
#    if user_id < len(users):
#        users[user_id] = user
#        return {"message":"updated","Notify":notify,"data": user}
#    return {"error":"user not found"}

#================== RESPONSE BODY ======================

#class User(BaseModel):
#    name:str
#    age:int
#    password:str
#
#class UserResponse(BaseModel):         # Response body (in which we assign data that we wanted to show to the client and hide sensitive data)
#    name:str
#    age:int
#
#@app.get("/User",response_model=UserResponse)
#def get_user():
#    return { "name":"abhishek","age":20,"password":"abhi233"}

#=============== STATUS CODE & RESPONSE =================

from fastapi import status,HTTPException

#@app.post("/User",status_code=status.HTTP_201_CREATED)     # HTTP status code
#def create_user():
#    return {"message":"user created"}
#
#@app.get("/User")
#def get_user():
#    return {
#        "status":"Sucess",                     # Custom Response
#        "message":"user fetached",
#        "data":{
#            "name":"abhi","age":20
#        }
#
#    }
#
#@app.get("/users/{user_id}")
#def get_users(user_id:int):
#    if user_id != 1 :
#         raise HTTPException(            # ERROR handling basic
#             status_code= 404,
#             detail="User not found"
#         )
#    return {
#        "id":1,
#        "name":"abhi",
#        "age":20
#    }
#
#
#===============Exception Handling ==============

#from fastapi import HTTPException,Response
#from fastapi.responses import JSONResponse
#class UserNotFound(Exception):
#    def __init__(self,name:str):
#        self.name = name
#
#@app.get("/user/{name}")
#def get_user(name:str):
#    if name != "abhi":
#        raise UserNotFound(name)
#    return {
#        "name":name
#    }
#
#
#@app.exception_handler(UserNotFound)
#def user_not_found(request:Request,exc:UserNotFound):
#    return JSONResponse(
#        status_code=404,
#        content={
#            "status": "error",
#            "message":f"user {exc.name} not found"
#        }
#    )

#================== DEPENDENCY INJECTION =================
from fastapi import Depends,Header,HTTPException
def logic():
    return{
        "message":"Logic executed"
    }
@app.get("/home")
def get_logic(data=Depends(logic)):      # inject logic in it this slove duplicate code we can use same logic in diff api
    return data

@app.get("/Dashboard")
def get_dashboard(data=Depends(logic)):
    return{
        "message":data
    }

def verify_token(token:str=Header(None)):      # Autherized injection
    if token != "abhishek":
        raise HTTPException(
            status_code=401,
            detail="unautherized user"
        )
    return{
        "message":"autherized user"
    }

@app.get("/secure")
def get_secure(user:str=Depends(verify_token)):
    return {
        "message":"secure data access",
        "user":user
    }

#============== MIDDLEWARE ==============
from fastapi import Request
import time

#@app.middleware("http")
#async def my_middleware(request:Request,call_next):       # in middleware its take client req and send to server "request received" then server send response to middleware ,middleware send reponse to client "response sent"
#
#    print("Request received")
#    response = await call_next(request)
#    print("response sent")
#    return response

@app.middleware("http")
async def mymiddelware(request:Request,next_call):      # logging middleware 
    start_time= time.time()
    response = await next_call(request)
    process= time.time()-start_time
    print(f"Path:{request.url.path} | Time:{process}")
    return response


