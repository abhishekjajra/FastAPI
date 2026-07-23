from fastapi import FastAPI
from bs4 import BeautifulSoup
import requests
import time

app = FastAPI()

@app.get("/news")
def get_news():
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


@app.get("/hackernews")
def get_hacknews(page:int=1,limit:int=5):
    url="https://news.ycombinator.com/"
    headers = {
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
    }
    response=requests.get(url,headers=headers)
    soup= BeautifulSoup(response.text,"html.parser")
    headline=[]
    for item in soup.find_all("span",class_="titleline"):
        headline.append(item.text.strip())
    # pagination logic 
    start=(page-1)*limit
    end=start+limit


    return {
        "Page":page,
        "limit":limit,
        "Total":len(headline),
        "data":headline[start:end]
    }

# using cache

cache=[]   #cache data
last_fetch=0
@app.get("/hack")
def hack():
    global cache,last_fetch
    start=time.time()
    if time.time() - last_fetch>60:
        print("fetching fresh data")

        url = "https://news.ycombinator.com/"
        response = requests.get(url)
        soup = BeautifulSoup(response.text,"html.parser")
        cache =[item.text for item in soup.find_all("span",class_="titleline")]
        last_fetch = time.time()
    else:
        print("using cache data")

    end=time.time()
    time_taken=round(end-start,4)
    print("time taken:",time_taken)



    return{
        "data":cache
    }

