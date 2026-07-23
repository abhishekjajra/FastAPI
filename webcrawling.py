from fastapi import FastAPI
from bs4 import BeautifulSoup
import requests

app = FastAPI()

@app.get("/fastapi")
def get_fastapi():
    url="https://indianexpress.com/"
    headers = {
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
    }
    response=requests.get(url,headers=headers)
    soup= BeautifulSoup(response.text,"html.parser")
    headline=[]
    for item in soup.find_all("a",class_="article-click topblockNews__sidebarLink"):
        headline.append(item.text.strip())

    return {
        "headlines":headline
    }