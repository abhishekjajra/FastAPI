from fastapi import FastAPI,Request
from slowapi import Limiter,_rate_limit_exceeded_handler
from slowapi.util import get_remote_address
from slowapi.errors import RateLimitExceeded
from fastapi.responses import JSONResponse

app=FastAPI()
# Limiter Setup
limiter = Limiter(key_func=get_remote_address)
app.state.limiter = limiter

# error handle
#@app.exception_handler(RateLimitExceeded)
#def ratelimit(request: Request,exc:RateLimitExceeded):
#    return JSONResponse(status_code=429,content={"details":"Too many request"})
# OR
app.add_exception_handler(RateLimitExceeded,_rate_limit_exceeded_handler)


# set limiter on api
@app.get("/web")
@limiter.limit("5/minutes")
def web(request:Request):
    return{"message":"successs"}