from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

app=FastAPI()

origin={
    "http://Frontend_url"
}

#apply cros middleware

app.add_middleware(
    CORSMiddleware,
    allow_origins=[origin], # allow frontend
    allow_methods=["*"],  # GET,POST,PUT,DELETE
    allow_headers=["*"],
    allow_crendentials = True)