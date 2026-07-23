#from sqlalchemy import create_engine,Integer,String,Column
#from sqlalchemy.orm import sessionmaker,declarative_base,Session
#from fastapi import FastAPI,Depends
#
#app = FastAPI()
#url = "sqlite:///./test.db"
#
#engine = create_engine(url,connect_args={"check_same_thread": False})
#
#sessionlocal = sessionmaker(bind=engine)
#
#base = declarative_base()
#
#class todo(base):
#    __tablename__ = "todos"
#
#    id = Column(Integer,primary_key=True,index = True)
#    title = Column(String)
#    completed = Column(String)
#
#base.metadata.create_all(bind=engine)
#
#def get_db():
#    db = sessionlocal()
#    try:
#        yield db
#    finally:
#        db.close()
#
#@app.get("/")
#def home(db: Session=Depends(get_db)):
#    return{
#        "message":"db connected"
#    }
#
#


from sqlalchemy import create_engine,Integer,String,Column
from sqlalchemy.orm import sessionmaker,declarative_base,Session
from fastapi import FastAPI,Depends,HTTPException
from config import Settings

app = FastAPI()
url = Settings.DB_URL
engine = create_engine(url,connect_args={"check_same_thread": False})
sessionlocal = sessionmaker(bind=engine)
base = declarative_base()
class todo(base):
    __tablename__ = "todos"
    id = Column(Integer,primary_key=True,index=True)
    title = Column(String)
    completed = Column(String)

base.metadata.create_all(bind = engine)

def get_db():
    db = sessionlocal()
    try:
        yield db
    finally:
        db.close()
@app.post("/todo")
def create_todo(title:str,db:Session=Depends(get_db)):     # Create data with db
    todos = todo(title=title,completed = False)
    db.add(todos)
    db.commit()
    db.refresh(todos)
    return{
        "message":"todo created",
        "data":todos
    }
@app.get("/todo")
def get_todo(db:Session=Depends(get_db)):
    Todos = db.query(todo).all()
    return{
        "Total": len(Todos),
        "data":Todos
    }
@app.get("/todo/{todo_id}")
def get_todos(todo_id:int,db:Session=Depends(get_db)):
    todoo = db.query(todo).filter(todo.id == todo_id).first()
    if not todoo :
        raise HTTPException(status_code=404,detail="not found")
    return todoo
        
@app.put("/todo/{todo_id}")
def update(todo_id:int,title=str,db:Session=Depends(get_db)):
    todos =db.query(todo).filter(todo.id==todo_id).first()
    if not todos:
        raise HTTPException(status_code=404,detail="Not found")
    todos.title=title
    db.commit()
    db.refresh(todos)
    return{
        "message":"Updated",
        "data": todos
    }

@app.delete("/todo/{todo_id}")
def delete_todo(todo_id:int,db:Session=Depends(get_db)):
    todos = db.query(todo).filter(todo.id==todo_id).first()
    if not todos:
        raise HTTPException(status_code=404,detail="not found")
    db.delete(todos)
    db.commit()
    return{"message":"deleted"}