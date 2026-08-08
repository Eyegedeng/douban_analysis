import pymysql

DB_CONFIG = {
    "host": "localhost",
    "user": "root",
    "password": "123456",
    "database": "douban",
    "charset": "utf8mb4",
}


def get_conn():
    return pymysql.connect(**DB_CONFIG)


def init_db():
    """建库 + 建表"""
    conn = pymysql.connect(
        host=DB_CONFIG["host"],
        user=DB_CONFIG["user"],
        password=DB_CONFIG["password"],
        charset=DB_CONFIG["charset"],
    )
    cursor = conn.cursor()
    cursor.execute("CREATE DATABASE IF NOT EXISTS douban DEFAULT CHARSET utf8mb4")
    cursor.close()
    conn.close()

    conn = get_conn()
    cursor = conn.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS top250 (
            id INT AUTO_INCREMENT PRIMARY KEY,
            `rank` INT,
            title VARCHAR(200),
            `year` INT,
            country VARCHAR(100),
            genre VARCHAR(200),
            rating FLOAT,
            director VARCHAR(200),
            rating_count INT,
            quote TEXT,
            poster VARCHAR(500)
        ) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4
    """)
    conn.commit()
    cursor.close()
    conn.close()


def movie_count():
    conn = get_conn()
    cursor = conn.cursor()
    cursor.execute("SELECT COUNT(*) FROM top250")
    count = cursor.fetchone()[0]
    cursor.close()
    conn.close()
    return count


def insert_movies(df):
    conn = get_conn()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM top250")  # 每次重新导入先清表
    for _, row in df.iterrows():
        cursor.execute("""
            INSERT INTO top250 (`rank`, title, `year`, country, genre, rating, director, rating_count, quote, poster)
            VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s)
        """, (
            int(row["排名"]),
            row["电影名"],
            int(row["年份"]),
            row["国家"],
            row["类型"],
            float(row["评分"]),
            row["导演"],
            int(row["评价人数"]),
            row["影评"],
            row["海报"],
        ))
    conn.commit()
    cursor.close()
    conn.close()


def get_movies(page=1, page_size=20, search=""):
    conn = get_conn()
    cursor = conn.cursor(pymysql.cursors.DictCursor)
    offset = (page - 1) * page_size

    cursor.execute("SELECT COUNT(*) as total FROM top250 WHERE title LIKE %s", (f"%{search}%",))
    total = cursor.fetchone()["total"]

    cursor.execute("""
        SELECT * FROM top250
        WHERE title LIKE %s
        ORDER BY `rank`
        LIMIT %s OFFSET %s
    """, (f"%{search}%", page_size, offset))
    rows = cursor.fetchall()

    cursor.close()
    conn.close()
    return {"data": rows, "total": total, "page": page, "page_size": page_size}


def get_movie_by_id(movie_id):
    conn = get_conn()
    cursor = conn.cursor(pymysql.cursors.DictCursor)
    cursor.execute("SELECT * FROM top250 WHERE id = %s", (movie_id,))
    row = cursor.fetchone()
    cursor.close()
    conn.close()
    return row


def get_stats():
    """一次性返回所有看板统计数据"""
    conn = get_conn()
    cursor = conn.cursor(pymysql.cursors.DictCursor)

    # 评分分布（饼图用4区间 + 直方图用原始值）
    # pd.cut(bins=[0, 9.0, 9.3, 9.5, 10.0], right=True) → (lower, upper]
    cursor.execute("""
        SELECT
            SUM(CASE WHEN rating <= 9.0 THEN 1 ELSE 0 END) as lt90,
            SUM(CASE WHEN rating > 9.0 AND rating <= 9.3 THEN 1 ELSE 0 END) as r90_93,
            SUM(CASE WHEN rating > 9.3 AND rating <= 9.5 THEN 1 ELSE 0 END) as r93_95,
            SUM(CASE WHEN rating > 9.5 THEN 1 ELSE 0 END) as gt95
        FROM top250
    """)
    rating_dist = cursor.fetchone()

    # 原始评分（直方图用）
    cursor.execute("SELECT rating FROM top250 ORDER BY rating")
    ratings_raw = [r["rating"] for r in cursor.fetchall()]

    # 评价人数 Top 10
    cursor.execute("""
        SELECT title, rating_count FROM top250 ORDER BY rating_count DESC LIMIT 10
    """)
    top_reviewed = cursor.fetchall()

    # 评分 vs 评价人数散点
    cursor.execute("SELECT title, rating, rating_count FROM top250")
    scatter_data = cursor.fetchall()

    # 导演上榜次数 Top 10（只取中文名）
    cursor.execute("""
        SELECT SUBSTRING_INDEX(director, ' ', 1) as director, COUNT(*) as cnt
        FROM top250
        GROUP BY SUBSTRING_INDEX(director, ' ', 1)
        ORDER BY cnt DESC LIMIT 10
    """)
    top_directors = cursor.fetchall()

    # 各年代电影数量
    cursor.execute("""
        SELECT FLOOR(`year` / 10) * 10 as decade, COUNT(*) as cnt
        FROM top250 GROUP BY decade ORDER BY decade
    """)
    decade_counts = cursor.fetchall()

    # 国家上榜 Top 10 + 均分（拆分多国家电影）
    cursor.execute("SELECT country, rating FROM top250")
    countries_raw = cursor.fetchall()
    country_agg = {}
    for row in countries_raw:
        for c in row["country"].split(" "):
            c = c.strip()
            if c:
                if c not in country_agg:
                    country_agg[c] = {"cnt": 0, "ratings": []}
                country_agg[c]["cnt"] += 1
                country_agg[c]["ratings"].append(row["rating"])
    country_list = sorted(country_agg.items(), key=lambda x: x[1]["cnt"], reverse=True)[:10]
    country_stats = [{"country": k, "cnt": v["cnt"], "avg_rating": round(sum(v["ratings"]) / len(v["ratings"]), 2)} for k, v in country_list]
    country_stats.reverse()  # 按数量升序（前端横条图）

    # 类型分布
    cursor.execute("SELECT genre FROM top250")
    genres_raw = cursor.fetchall()
    genre_count = {}
    for row in genres_raw:
        for g in row["genre"].split(" "):
            g = g.strip()
            if g:
                genre_count[g] = genre_count.get(g, 0) + 1
    genre_sorted = sorted(genre_count.items(), key=lambda x: x[1])

    # 汇总
    cursor.execute("""
        SELECT
            COUNT(*) as total,
            ROUND(AVG(rating), 2) as avg_rating,
            MIN(`year`) as min_year,
            MAX(`year`) as max_year
        FROM top250
    """)
    summary = cursor.fetchone()
    summary["country_count"] = len(country_agg)

    cursor.close()
    conn.close()

    return {
        "summary": summary,
        "rating_dist": rating_dist,
        "top_reviewed": top_reviewed,
        "scatter_data": scatter_data,
        "top_directors": top_directors,
        "decade_counts": decade_counts,
        "country_stats": country_stats,
        "genre_sorted": [{"name": k, "cnt": v} for k, v in genre_sorted],
        "ratings_raw": ratings_raw,
    }
