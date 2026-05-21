CREATE DATABASE netflix_system;
USE netflix_system;

CREATE TABLE movie_stats (
    movie_title VARCHAR(255) PRIMARY KEY,
    watch_count INT DEFAULT 0
);

CREATE TABLE user_history (
    user_id INT,
    movie_title VARCHAR(255),
    watched_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);