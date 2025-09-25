# Import required libraries for database operations and data manipulation
import pandas as pd
from sqlalchemy import create_engine
import os

# STEP 1: Setup database connection
# Get the directory of this script and construct absolute path to database
script_dir = os.path.dirname(os.path.abspath(__file__))
db_path = os.path.join(script_dir, "..", "data", "imdb.db")
# Create SQLAlchemy engine for database connection
engine = create_engine(f"sqlite:///{db_path}", echo = False)

# STEP 2: Define query functions for different analyses

def top_movies(limit=10):
    """Get top movies by rating - demonstrates basic SQL SELECT with ORDER BY and LIMIT"""
    query = f"""
    SELECT Title, Rating, Year
    FROM movies
    ORDER BY Rating DESC
    LIMIT {limit};
    """
    # Execute query and return as pandas DataFrame
    return pd.read_sql(query, con=engine)

def genre_avg_revenue():
    """Calculate average revenue by genre - demonstrates GROUP BY and aggregation functions"""
    query = """
    SELECT Genre, AVG("Revenue (Millions)") as avg_revenue 
    FROM movies
    WHERE "Revenue (Millions)" IS NOT NULL
    GROUP BY Genre
    ORDER BY avg_revenue DESC;
    """
    # Execute aggregation query and return results
    return pd.read_sql(query, engine)

def rating_vs_revenue():
    """Get rating and revenue data for correlation analysis - demonstrates filtering with multiple conditions"""
    query = """
    SELECT Rating, "Revenue (Millions)" as revenue
    FROM movies
    WHERE "Revenue (Millions)" IS NOT NULL AND Rating IS NOT NULL;
    """
    # Return clean data for scatter plot analysis
    return pd.read_sql(query, engine)

def yearly_trend():
    """Analyze trends over years - demonstrates GROUP BY with multiple aggregations"""
    query = """
    SELECT Year, AVG(Rating) as avg_rating, AVG("Revenue (Millions)") as avg_revenue
    FROM movies
    GROUP BY Year
    ORDER BY Year;
    """
    # Return yearly aggregated data for trend analysis
    return pd.read_sql(query, engine)

def director_success():
    """Find successful directors - demonstrates HAVING clause and complex filtering"""
    query = """
    SELECT Director, COUNT(*) as movie_count, AVG(Rating) as avg_rating
    FROM movies
    WHERE Director IS NOT NULL
    GROUP BY Director
    HAVING movie_count > 3
    ORDER BY avg_rating DESC
    LIMIT 10;
    """
    # Return top directors with minimum movie count requirement
    return pd.read_sql(query, engine)

def genre_popularity_over_time():
    """Track genre trends over time - demonstrates multi-dimensional grouping"""
    query = """
    SELECT Genre, Year, COUNT(*) as movie_count
    FROM movies
    WHERE Genre IS NOT NULL AND Year IS NOT NULL
    GROUP BY Genre, Year
    ORDER BY Year, movie_count DESC;
    """
    return pd.read_sql(query, engine)

def get_actor_data():
    """Get actor data for collaboration analysis"""
    query = "SELECT Title, Actors FROM movies WHERE Actors IS NOT NULL;"
    return pd.read_sql(query, con=engine)

def top_movies_by_genre():
    """Get top 3 movies per genre - demonstrates RANK() window function with PARTITION BY"""
    query = """
    WITH genre_ranked AS (
        SELECT Genre, Title, Rating,
               RANK() OVER (PARTITION BY Genre ORDER BY Rating DESC) AS genre_rank
        FROM movies
        WHERE Genre IS NOT NULL
    )
    SELECT Genre, Title, Rating, genre_rank FROM genre_ranked WHERE genre_rank <= 3;
    """
    return pd.read_sql(query, con=engine)

def avg_revenue_by_genre():
    """Calculate average revenue by genre - optimized version for better performance"""
    query = """
    SELECT Genre, AVG("Revenue (Millions)") AS avg_revenue
    FROM movies
    WHERE "Revenue (Millions)" IS NOT NULL AND Genre IS NOT NULL
    GROUP BY Genre
    ORDER BY avg_revenue DESC;
    """
    return pd.read_sql(query, con=engine)

def yoy_revenue_growth():
    """Calculate year-over-year revenue growth - demonstrates LAG window function"""
    query = """
    SELECT "Year",
           SUM("Revenue (Millions)") AS total_revenue,
           LAG(SUM("Revenue (Millions)")) OVER (ORDER BY "Year") AS prev_year,
           ROUND((SUM("Revenue (Millions)") - LAG(SUM("Revenue (Millions)")) OVER (ORDER BY "Year")) * 100.0 / LAG(SUM("Revenue (Millions)")) OVER (ORDER BY "Year"), 2) AS yoy_growth
    FROM movies
    GROUP BY "Year"
    ORDER BY "Year";
    """
    return pd.read_sql(query, con=engine)


if __name__ == "__main__":
    print("=== Top 5 Movies ===")
    print(top_movies(5))
    print("\n=== Genre Average Revenue ===")
    print(genre_avg_revenue().head())
    print("\n=== Rating vs Revenue (Sample) ===")
    print(rating_vs_revenue().head())
    print("\n=== Yearly Trend (Sample) ===")
    print(yearly_trend().head())
    print("\n=== Director Success ===")
    print(director_success())
    print("\n=== Genre Popularity Over Time (Sample) ===")
    print(genre_popularity_over_time().head())
    print("\n=== Top Movies by Genre (Sample) ===")
    print(top_movies_by_genre().head())
    print("\n=== Average Revenue by Genre (Sample) ===")
    print(avg_revenue_by_genre().head())
    print("\n=== Year-over-Year Revenue Growth (Sample) ===")
    print(yoy_revenue_growth().head())


