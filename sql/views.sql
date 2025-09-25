-- View : Top rated Movies by genre
CREATE VIEW vw_top_rated_movies_by_genre AS
SELECT g."Genre", m."Title", m."Rating"
FROM movies m 
JOIN movie_genres mg ON m.movie_id = mg.movie_id
JOIN genre g ON mg.genre_id = g.genre_id
WHERE m."Rating" >= 8
ORDER BY g."Genre", m."Rating" DESC;

-- View : Avarage Revenue by Director
CREATE VIEW vw_avg_revenue_by_director AS
SELECT d."Director", AVG(m."Revenue (Millions)") AS avg_revenue
FROM movies m
JOIN movie_genres mg ON m.movie_id = mg.movie_id
join genre g ON mg.genre_id = g.genre_id
WHERE m."Rating" >= 8
ORDER BY g."Genre", m."Rating" DESC;
