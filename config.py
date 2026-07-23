import os
from dotenv import load_dotenv

load_dotenv()

class settings:
    DB_URL = os.getenv("url")
    Origin= os.getenv("origin")
    Secret_Key=os.getenv("SECRET_KEY")
    ALGORITHAM=os.getenv("ALGORITHAM")




Settings=settings()