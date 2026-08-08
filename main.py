import sys
import os
import requests
import pandas as pd
import numpy as np
from bs4 import BeautifulSoup
from fastapi import FastAPI, Query, Request
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import Response
from fastapi.staticfiles import StaticFiles
from contextlib import asynccontextmanager

from database import init_db, movie_count, insert_movies, get_movies, get_movie_by_id, get_stats

# ========== 爬虫 ==========

def scrape_top250():
    url = "https://movie.douban.com/top250?"
    headers = {
        "user-agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
                       "(KHTML, like Gecko) Chrome/150.0.0.0 Safari/537.36 Edg/150.0.0.0"
    }
    movies = []
    for start in range(0, 250, 25):
        response = requests.get(url=url, params={"start": start}, headers=headers)
        soup = BeautifulSoup(response.text, "lxml")
        for item in soup.select(".item"):
            rank = item.select_one(".pic em").get_text()
            info = item.select_one(".info")
            title = info.select(".hd a span")[0].get_text()
            rating = info.select(".rating_num")[0].get_text()

            bd_p = info.select(".bd p")[0]
            lines = list(bd_p.stripped_strings)
            director_line = lines[0]
            director = director_line.split("主演")[0].split("...")[0].split("/")[0].strip()
            info_parts = [p.strip() for p in lines[1].split("/")]
            year = info_parts[0].split("(")[0].strip()
            country = info_parts[-2]
            genre = info_parts[-1]

            poster = item.select_one(".pic img")["src"]
            rating_count = info.select(".bd > div span")[-1].get_text()
            quote_tag = info.select_one(".quote span")
            quote = quote_tag.get_text() if quote_tag else "无"

            movies.append({
                "排名": rank,
                "电影名": title,
                "年份": year,
                "国家": country,
                "类型": genre,
                "评分": rating,
                "导演": director,
                "评价人数": rating_count,
                "影评": quote,
                "海报": poster,
            })
    return pd.DataFrame(movies)


# ========== 清洗 ==========

def clean_data(df):
    df["导演"] = df["导演"].str.replace("导演: ", "")
    df["评价人数"] = df["评价人数"].str.replace("人评价", "")
    df["评价人数"] = df["评价人数"].ffill().astype(int)
    df["评分"] = df["评分"].astype(float)
    df["排名"] = df["排名"].astype(int)
    df["年份"] = df["年份"].astype(int)
    return df


# ========== FastAPI 生命周期 ==========

@asynccontextmanager
async def lifespan(app: FastAPI):
    init_db()
    if movie_count() == 0:
        print("数据库为空，开始爬取豆瓣 Top 250...")
        df = scrape_top250()
        df = clean_data(df)
        insert_movies(df)
        print(f"入库完成，共 {len(df)} 条数据")
    else:
        print(f"数据库中已有 {movie_count()} 条数据，跳过爬取")
    yield


app = FastAPI(lifespan=lifespan, title="豆瓣 Top 250 API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)


# ========== API 端点 ==========

@app.get("/api/movies")
def api_movies(page: int = Query(1, ge=1), page_size: int = Query(20, ge=1, le=100), search: str = ""):
    return get_movies(page, page_size, search)


@app.get("/api/movies/{movie_id}")
def api_movie_detail(movie_id: int):
    movie = get_movie_by_id(movie_id)
    return movie or {"error": "not found"}


@app.get("/api/stats/dashboard")
def api_dashboard():
    return get_stats()


@app.get("/api/stats/{stat_type}")
def api_stats_detail(stat_type: str):
    all_stats = get_stats()
    key_map = {
        "decades": "decade_counts",
        "countries": "country_stats",
        "genres": "genre_sorted",
        "ratings": "rating_dist",
        "directors": "top_directors",
    }
    key = key_map.get(stat_type)
    return all_stats.get(key, {"error": f"unknown stat type: {stat_type}"}) if key else {"error": "unknown"}


# ========== 海报代理（绕过豆瓣防盗链） ==========

@app.get("/api/poster")
def poster_proxy(url: str):
    resp = requests.get(url, headers={"Referer": "https://movie.douban.com/"})
    return Response(content=resp.content, media_type=resp.headers.get("content-type", "image/jpeg"))


# ========== 生产环境：挂载前端静态文件 ==========
frontend_dist = os.path.join(os.path.dirname(__file__), "frontend", "dist")
if os.path.exists(frontend_dist):
    app.mount("/", StaticFiles(directory=frontend_dist, html=True), name="frontend")
