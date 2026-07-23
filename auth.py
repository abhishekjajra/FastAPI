#from fastapi import FastAPI,Header,HTTPException,Depends
#from jose import jwt
#from datetime import datetime,timedelta,timezone
#
#app = FastAPI()
 #JWT SETUP
#SECRET_KEY = "secretkey"
#ALGORITHM = "HS256"
#def create_token(data:dict):
#    to_endcode=data.copy()
#    expire = datetime.now(timezone.utc) + timedelta(minutes=30)
#    to_endcode.update(
#        {"exp":expire}
#    )
#    token = jwt.encode(to_endcode,SECRET_KEY,algorithm=ALGORITHM)
#    return token
#
#@app.post("/login")
#def login(username:str,password:str):
#    if username!= "admin" or password!= "1234" :
#        raise HTTPException(
#            status_code= 401,
#            detail="invaild username or password"
#        )
#    token= create_token(
#        {"sub":username}
#    )
#    return{
#        "access_token":token
#    }
#def verify_token(token: str = Header(None)):
#    try:
#        payload = jwt.decode(token,SECRET_KEY,algorithms=ALGORITHM)
#        return payload
#    except:
#        raise HTTPException(
#            status_code=401,
#            detail="token invaild or expired"
#        )
#
#@app.get("/secure")
#def secure(user = Depends(verify_token)):
#    return{
#        "message":"secure data accessed"
#    }



from fastapi import FastAPI,Header,HTTPException,Depends
import jwt,bcrypt
from fastapi.security import OAuth2PasswordBearer,OAuth2PasswordRequestForm
from datetime import timezone,timedelta,datetime
import os
from dotenv import load_dotenv

app = FastAPI()
load_dotenv()

#JWT setup
SECRET_KEY = os.getenv("SECRET_KEY")
ALGORITHM = os.getenv("ALGORITHM")
ACCESS_TOKEN_EXPIRE_MINUTES = 30

#Oath setup
Oath2_schema = OAuth2PasswordBearer(tokenUrl="login")



# Hash password
def hash_password(password:str):
    pwd_bytes=password.encode('utf-8')
    salt = bcrypt.gensalt()
    return bcrypt.hashpw(pwd_bytes,salt).decode("utf-8")

# verify 
def verify_password(plain_password:str,hash_password:str):
    return bcrypt.checkpw(plain_password.encode('utf-8'),hash_password.encode('utf-8'))
#dummy db setup
fake_user = {
    "admin":{"username":"admin","hash_password":hash_password("1234")}
}
# create token
def create_token(data:dict):
    to_encode=data.copy()
    expire=datetime.now(timezone.utc)+timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)
    to_encode.update({"exp":expire})
    token = jwt.encode(to_encode,SECRET_KEY,algorithm=ALGORITHM)
    return token

@app.post("/login")
def login(data:OAuth2PasswordRequestForm=Depends()):
    user = fake_user.get(data.username)
    if not user or not verify_password(data.password,user["hash_password"]):
        raise HTTPException(status_code=400,detail="invalid user or password")
    access_token = create_token({"sub":data.username})
    return{
        "access_token":access_token,
        "token_type":"bearer"
    }

def verify_token(token: str = Depends(Oath2_schema)):
    try:
        payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
        username: str = payload.get("sub")
        if username is None:
            raise HTTPException(status_code=401, detail="invalid token")
        return username
    except (jwt.PyJWTError,jwt.exceptions.DecodeError):
        raise HTTPException(status_code=401, detail="invalid token or expired token")
    
@app.get("/secure")
def secure(username: str=Depends(verify_token)):
    return{
        "message":"you have access to secure data",
        "user":username
    }
