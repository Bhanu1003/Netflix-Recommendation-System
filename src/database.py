import mysql.connector

def connect():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="your_password",
        database="netflix_system"
    )

def log_watch(user_id, movie):
    conn = connect()
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO user_history (user_id, movie_title)
        VALUES (%s, %s)
    """, (user_id, movie))

    cursor.execute("""
        INSERT INTO movie_stats (movie_title, watch_count)
        VALUES (%s, 1)
        ON DUPLICATE KEY UPDATE watch_count = watch_count + 1
    """, (movie,))

    conn.commit()
    conn.close()

def get_popularity(df):
    conn = connect()
    cursor = conn.cursor()

    cursor.execute("SELECT movie_title, watch_count FROM movie_stats")
    data = dict(cursor.fetchall())

    conn.close()

    return df['title'].map(lambda x: data.get(x, 0))