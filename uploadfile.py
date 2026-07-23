#from fastapi import UploadFile,File,HTTPException,FastAPI
#from fastapi.staticfiles import StaticFiles
#import os
#import shutil
#
#app=FastAPI()
#
##ensure upload file exist
#
#UPLOAD_DIR = "uploads"
#if not os.path.exists(UPLOAD_DIR):
#    os.makedirs(UPLOAD_DIR)
#
#  #static file setup
#app.mount("/File",StaticFiles(directory=UPLOAD_DIR),name="files")
#
## Upload file api 
#@app.post("/UploadFile")
#def upload(file:UploadFile=File(...)):
#    filename=file.filename
#    file_path = os.path.join(UPLOAD_DIR,filename)
#
#    if not filename:
#        raise HTTPException(status_code=400,detail="file not selected")
#    with open(file_path,"wb") as buffer:
#        shutil.copyfileobj(file.file,buffer)
#
#    return{"message":"file uploaded",
#           "filename":filename,
#           "File_url":f"http://127.0.0.1:8000/File/{filename}"}
#
## Get file url api
#@app.get("/File/{filename}")
#def get_file(filename:str):
#    file_path=os.path.join(UPLOAD_DIR,filename)
#    if not os.path.exists(file_path):
#        raise HTTPException(status_code=404,detail="File not found")
#    
#    return{
#        "file_url":f"http://127.0.0.1:8000/File/{filename}"
#    }
## home api
#@app.get("/home")
#def home():
#    return{"message":"File uploaded api running"}


from fastapi import FastAPI,File,UploadFile,HTTPException
from fastapi.staticfiles import StaticFiles
import os,shutil

app=FastAPI()
UPLOAD_DIR="uploads"
if not os.path.exists(UPLOAD_DIR):
    os.makedirs(UPLOAD_DIR)

app.mount("/File",StaticFiles(directory=UPLOAD_DIR),name="File")

@app.post("/upload")
def upload(file:UploadFile=File(...)):
    filename=file.filename
    file_path=os.path.join(UPLOAD_DIR,filename)
    if not filename:
        raise HTTPException(status_code=400,detail="file not selected")
    with open(file_path,"wb") as buffer:
        shutil.copyfileobj(file.file,buffer)
    return{
        "message":"File Uploaded",
        "filename":filename,
        "File_URL":"http://127.0.0.1:8000/File/{filename}"
    }

@app.get("/File/{filename}")
def get_file(filename:str):
    file_path=os.path.join(UPLOAD_DIR,filename)
    if not os.path.exists(file_path):
        raise HTTPException(status_code=404,detail="file not found")
    return{"File_URL":"http://127.0.0.1:8000/File/{filename}"}
