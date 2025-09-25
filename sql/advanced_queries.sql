/*
ADVANCED SQL QUERIES - IMDB ANALYSIS
===================================
This file demonstrates advanced SQL techniques including:
- Window functions (RANK, LAG)
- Common Table Expressions (CTEs) 
- Complex aggregations
- Year-over-year analysis
*/

-- QUERY 1: Window Function - Top 3 movies by rating per genre
-- Demonstrates: RANK() OVER with PARTITION BY
-- Purpose: Find best movies in each genre for recommendations
WITH genre_ranked AS (
    SELECT Genre, Title, Rating,
           RANK() OVER (PARTITION BY Genre ORDER BY Rating DESC) AS genre_rank
    FROM movies
    WHERE Genre IS NOT NULL AND Rating IS NOT NULL
)
SELECT Genre, Title, Rating, genre_rank 
FROM genre_ranked 
WHERE genre_rank <= 3
ORDER BY Genre, genre_rank;

-- QUERY 2: CTE - Average revenue by genre  
-- Demonstrates: Common Table Expression with aggregation
-- Purpose: Compare genre profitability
SELECT Genre, AVG("Revenue (Millions)") AS avg_revenue
FROM movies
WHERE "Revenue (Millions)" IS NOT NULL AND Genre IS NOT NULL
GROUP BY Genre
ORDER BY avg_revenue DESC;

-- QUERY 3: Year-over-Year Revenue Growth
-- Demonstrates: LAG window function for time-series analysis
-- Purpose: Track industry growth trends over time
SELECT "Year",
       SUM("Revenue (Millions)") AS total_revenue,
       LAG(SUM("Revenue (Millions)")) OVER (ORDER BY "Year") AS prev_year,
       ROUND((SUM("Revenue (Millions)") - LAG(SUM("Revenue (Millions)")) OVER (ORDER BY "Year")) * 100.0 / LAG(SUM("Revenue (Millions)")) OVER (ORDER BY "Year"), 2) AS yoy_growth
FROM movies
GROUP BY "Year"
ORDER BY "Year";
