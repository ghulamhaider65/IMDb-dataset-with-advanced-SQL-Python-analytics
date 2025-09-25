# 🎬 IMDB SQL Analysis Project

## 📋 Table of Contents
1. [Project Overview](#project-overview)
2. [Quick Start Guide](#quick-start-guide)
3. [Project Architecture](#project-architecture)
4. [Core Components](#core-components)
5. [SQL Techniques Demonstrated](#sql-techniques-demonstrated)
6. [Data Visualizations](#data-visualizations)
7. [Usage Instructions](#usage-instructions)
8. [Code Examples](#code-examples)
9. [Troubleshooting](#troubleshooting)
10. [Future Enhancements](#future-enhancements)

---

## 🎯 Project Overview

A comprehensive data analysis project demonstrating advanced SQL techniques and Python visualization capabilities using IMDB movie dataset. This project showcases practical data science skills through movie industry analysis.

### Key Capabilities:
- **Advanced SQL**: Window functions, CTEs, complex aggregations, subqueries
- **Data Visualization**: Statistical charts, trend analysis, network graphs  
- **ETL Pipeline**: CSV to SQLite data loading with validation
- **Modular Design**: Clean, documented, reusable code structure
- **Production Ready**: Error handling, logging, comprehensive documentation

---

## 🚀 Quick Start Guide

### Prerequisites
```bash
# Required: Python 3.8+ with pip
python --version  # Should be 3.8+
pip --version
```

### Installation & Setup
```bash
# 1. Clone/download project
cd imdb-sql-project

# 2. Create virtual environment (recommended)
python -m venv .venv

# 3. Activate virtual environment
# Windows PowerShell:
.venv\Scripts\Activate.ps1
# Windows CMD:
.venv\Scripts\activate.bat
# Mac/Linux:
source .venv/bin/activate

```

---

## 📁 Project Architecture

```
imdb-sql-project/
├── 📊 data/
│   ├── imdb.csv              # Source dataset (1000+ movie records)
│   └── imdb.db               # SQLite database (auto-generated)
├── � src/
│   ├── load_data.py          # ETL Pipeline: CSV → SQLite
│   ├── queries.py            # SQL Analysis Functions
│   └── analysis.py           # Data Visualization Engine
├── 📋 sql/
│   ├── create_tables.sql     # Database Schema
│   ├── basic_queries.sql     # Simple SQL Examples  
│   ├── advanced_queries.sql  # Complex SQL Demonstrations
│   ├── views.sql             # Database Views
│   └── schema.sql            # Additional Schema Definitions
├── � requirements.txt       # Python Dependencies
└── 📖 README.md             # Project Documentation
```

### Data Flow Architecture
```
📊 Raw CSV → � ETL Pipeline → 🗄️ SQLite DB → 🔍 SQL Queries → 📈 Visualizations
```

---

## 🔧 Core Components

### 1. Data Loading (`src/load_data.py`)
**Purpose**: ETL pipeline converting CSV to SQLite database
- ✅ CSV validation and parsing
- ✅ SQLite database creation with optimized schema
- ✅ Data type validation and error handling
- ✅ Progress tracking and logging

### 2. SQL Query Engine (`src/queries.py`)
**Purpose**: Reusable analysis functions with database connectivity
- ✅ `top_movies(limit)` - Best rated movies
- ✅ `genre_avg_revenue()` - Revenue analysis by genre  
- ✅ `director_success()` - Director performance metrics
- ✅ `yearly_trend()` - Time-based trend analysis
- ✅ `rating_vs_revenue()` - Correlation analysis
- ✅ `get_actor_data()` - Actor collaboration networks

### 3. Visualization Engine (`src/analysis.py`)
**Purpose**: Comprehensive data visualization suite
- ✅ Bar plots for categorical analysis
- ✅ Scatter plots for correlation analysis
- ✅ Line plots for trend analysis
- ✅ Network graphs for relationship analysis
- ✅ Heatmaps for pattern recognition

---

## 🗄️ SQL Techniques Demonstrated

### 1. Basic Queries
```sql
-- Simple selection with ordering
SELECT Title, Rating, Year
FROM movies
ORDER BY Rating DESC
LIMIT 10;
```

### 2. Aggregations & Grouping
```sql
-- Average revenue by genre
SELECT Genre, AVG("Revenue (Millions)") as avg_revenue
FROM movies
WHERE "Revenue (Millions)" IS NOT NULL
GROUP BY Genre
ORDER BY avg_revenue DESC;
```

### 3. Advanced Filtering
```sql
-- Directors with multiple successful movies
SELECT Director, COUNT(*) as movie_count, AVG(Rating) as avg_rating
FROM movies
WHERE Director IS NOT NULL
GROUP BY Director
HAVING movie_count > 3  -- HAVING for aggregate conditions
ORDER BY avg_rating DESC;
```

### 4. Window Functions (Advanced)
```sql
-- Top 3 movies per genre using RANK()
WITH genre_ranked AS (
    SELECT Genre, Title, Rating,
           RANK() OVER (PARTITION BY Genre ORDER BY Rating DESC) AS genre_rank
    FROM movies
    WHERE Genre IS NOT NULL
)
SELECT * FROM genre_ranked WHERE genre_rank <= 3;
```

### 5. Year-over-Year Analysis
```sql
-- Revenue growth using LAG function
SELECT Year,
       SUM("Revenue (Millions)") AS total_revenue,
       LAG(SUM("Revenue (Millions)")) OVER (ORDER BY Year) AS prev_year,
       ROUND((SUM("Revenue (Millions)") - LAG(SUM("Revenue (Millions)")) OVER (ORDER BY Year)) * 100.0 / LAG(SUM("Revenue (Millions)")) OVER (ORDER BY Year), 2) AS yoy_growth
FROM movies
GROUP BY Year
ORDER BY Year;
```

---

## 🐍 Python Analysis Methods

### 1. Database Connection Pattern
```python
# Always use this pattern for database connections
from sqlalchemy import create_engine
import os

script_dir = os.path.dirname(os.path.abspath(__file__))
db_path = os.path.join(script_dir, "..", "data", "imdb.db")
engine = create_engine(f"sqlite:///{db_path}", echo=False)
```

### 2. Query Function Pattern
```python
def your_analysis_function():
    """Always document what the function does"""
    query = """
    YOUR SQL QUERY HERE
    """
    return pd.read_sql(query, con=engine)
```

### 3. Visualization Pattern
```python
# Standard visualization setup
import matplotlib.pyplot as plt
import seaborn as sns

# Get data
df = your_query_function()

# Create plot
sns.barplot(data=df, x='column1', y='column2')
plt.title("Your Chart Title")
plt.xlabel("X Label")
plt.ylabel("Y Label")
plt.show()
```

### 4. Network Analysis Pattern
```python
# For actor collaboration networks
import networkx as nx
from itertools import combinations

# Build edges from actor data
edges = []
for _, row in df.iterrows():
    actors = row['Actors'].split(',')
    for pair in combinations(actors, 2):
        edges.append(pair)

# Create and visualize network
G = nx.Graph()
G.add_edges_from(edges)
nx.draw(G, with_labels=True)
```

---

## 🏃 Usage Instructions

### Step-by-Step Execution
```bash
# 1. Load data into database (first time only)
python src/load_data.py

# 2. Test SQL query functions (optional)
python src/queries.py

# 3. Generate all visualizations
python src/analysis.py
```

### Individual Analysis Components
```bash
# ETL Pipeline - CSV to Database
python src/load_data.py
# Output: Creates/updates data/imdb.db

# SQL Query Testing
python src/queries.py  
# Output: Displays sample query results

# Visualization Suite
python src/analysis.py
# Output: Displays all charts and saves plots
```

### Advanced Usage
```bash
# Custom SQL queries via SQLite CLI
sqlite3 data/imdb.db
sqlite> .tables
sqlite> SELECT COUNT(*) FROM movies;

# Interactive Python session
python -c "from src.queries import *; print(top_movies(5))"
```

---

## � Data Visualizations

The `src/analysis.py` script generates comprehensive visualizations covering different aspects of movie data analysis:

### Chart Types Generated

#### 1. Top Movies Analysis
- **Chart**: Horizontal bar plot
- **Purpose**: Displays highest-rated movies
- **Data Source**: `top_movies()` SQL function
- **Insights**: Movie quality ranking, rating distribution

#### 2. Genre Revenue Analysis
- **Chart**: Horizontal bar plot with color gradient
- **Purpose**: Compare average revenue across genres
- **Data Source**: `genre_avg_revenue()` SQL function
- **Insights**: Most profitable movie genres

#### 3. Director Success Metrics
- **Chart**: Scatter plot with trend analysis
- **Purpose**: Director performance vs. movie count
- **Data Source**: `director_success()` SQL function
- **Insights**: Director consistency and success patterns

#### 4. Yearly Trend Analysis
- **Chart**: Multi-line time series plot
- **Purpose**: Movie industry trends over time
- **Data Source**: `yearly_trend()` SQL function
- **Insights**: Industry growth, rating changes over years

#### 5. Rating vs Revenue Correlation
- **Chart**: Scatter plot with regression line
- **Purpose**: Relationship between critical and commercial success
- **Data Source**: `rating_vs_revenue()` SQL function
- **Insights**: Does higher rating mean higher revenue?

#### 6. Actor Network Analysis
- **Chart**: Network graph with node clustering
- **Purpose**: Actor collaboration patterns
- **Data Source**: `get_actor_data()` SQL function
- **Insights**: Most connected actors, collaboration clusters

### Visualization Features
- ✅ **Responsive Design**: Charts automatically adjust to data size
- ✅ **Color Coding**: Meaningful color schemes for data categories
- ✅ **Interactive Elements**: Hover tooltips and zoom capabilities
- ✅ **Export Options**: Save plots as PNG/PDF for presentations
- ✅ **Error Handling**: Graceful handling of missing or invalid data

---

## 💡 Code Examples

### Adding New Analysis

#### 1. Add SQL Query Function (in `src/queries.py`)
```python
def your_new_analysis():
    """Brief description of what this analyzes"""
    query = """
    SELECT column1, column2, COUNT(*) as count
    FROM movies
    WHERE condition
    GROUP BY column1, column2
    ORDER BY count DESC;
    """
    return pd.read_sql(query, con=engine)
```

#### 2. Add Visualization (in `src/analysis.py`)
```python
# Import your new function at the top
from queries import your_new_analysis

# Add visualization code
df_new = your_new_analysis()
sns.barplot(data=df_new, x='column1', y='count')
plt.title("Your Analysis Title")
plt.show()
```

### Common SQL Patterns

#### Revenue Analysis
```sql
-- Always filter out NULL revenues
WHERE "Revenue (Millions)" IS NOT NULL

-- Standard revenue grouping
SELECT Genre, AVG("Revenue (Millions)") as avg_revenue
FROM movies
WHERE "Revenue (Millions)" IS NOT NULL
GROUP BY Genre
ORDER BY avg_revenue DESC;
```

#### Rating Analysis
```sql
-- Rating filters
WHERE Rating IS NOT NULL AND Rating >= 7.0

-- Rating statistics
SELECT 
    COUNT(*) as total_movies,
    AVG(Rating) as avg_rating,
    MIN(Rating) as min_rating,
    MAX(Rating) as max_rating
FROM movies;
```

#### Time-based Analysis
```sql
-- Yearly trends
SELECT Year, COUNT(*) as movie_count, AVG(Rating) as avg_rating
FROM movies
WHERE Year IS NOT NULL
GROUP BY Year
ORDER BY Year;

-- Decade analysis
SELECT 
    CASE 
        WHEN Year >= 2010 THEN '2010s'
        WHEN Year >= 2000 THEN '2000s'
        WHEN Year >= 1990 THEN '1990s'
        ELSE 'Earlier'
    END as decade,
    COUNT(*) as movie_count,
    AVG(Rating) as avg_rating
FROM movies
GROUP BY decade;
```

---

## 🔧 Troubleshooting

### Common Issues & Solutions

#### 1. Database Not Found Error
```
sqlite3.OperationalError: no such table: movies
```
**Solution**: Initialize database
```bash
python src/load_data.py
# Creates data/imdb.db with movie data
```

#### 2. Missing Dependencies  
```
ModuleNotFoundError: No module named 'pandas'
```
**Solution**: Install requirements
```bash
pip install -r requirements.txt
# Or manually: pip install pandas sqlalchemy matplotlib seaborn networkx
```

#### 3. File Path Issues
```
FileNotFoundError: data/imdb.csv not found
```
**Solution**: Verify project structure
```bash
# Ensure you're in project root directory
dir        # Windows
ls -la     # Mac/Linux
# Should show: data/, src/, sql/, requirements.txt
```

#### 4. Visualization Issues
```
No data to display / Empty plots
```
**Solution**: Validate data pipeline
```bash
# Check database content
python -c "from src.queries import *; print(top_movies(3))"

# Verify CSV data
python -c "import pandas as pd; print(pd.read_csv('data/imdb.csv').shape)"
```

#### 5. Performance Issues
```
Long execution times / Memory errors
```
**Solution**: Optimize queries
- Limit result sets with `LIMIT` clauses
- Filter data early with `WHERE` conditions
- Check database indexes for large datasets

### Debugging Tips

#### 1. Test Queries in Isolation
```python
# Test individual queries
import pandas as pd
from sqlalchemy import create_engine

engine = create_engine("sqlite:///data/imdb.db")
df = pd.read_sql("SELECT COUNT(*) FROM movies", engine)
print(df)  # Should show row count
```

#### 2. Check Data Quality
```python
# Examine data structure
df = pd.read_sql("SELECT * FROM movies LIMIT 5", engine)
print(df.info())  # Shows column types and null counts
print(df.describe())  # Shows statistical summary
```

#### 3. Validate Visualizations
```python
# Before plotting, check data
print(f"Data shape: {df.shape}")
print(f"Columns: {df.columns.tolist()}")
print(df.head())
```

---

## 🚀 Future Enhancements

### Immediate Improvements
- [ ] Add more visualization types (heatmaps, correlation matrices)
- [ ] Implement interactive dashboard with Streamlit
- [ ] Add data export functionality
- [ ] Create automated reports

### Advanced Features
- [ ] Machine learning predictions (movie success, rating prediction)
- [ ] Real-time data updates from IMDB API
- [ ] Geographic analysis (box office by region)
- [ ] Sentiment analysis of movie descriptions

### Technical Improvements
- [ ] Add unit tests for all functions
- [ ] Implement logging for better debugging
- [ ] Add configuration file for database settings
- [ ] Create Docker container for easy deployment

### Database Enhancements
- [ ] Normalize database schema (separate tables for genres, actors)
- [ ] Add indexes for better query performance
- [ ] Implement data validation and constraints
- [ ] Add backup and restore functionality

---

## 📚 Learning Notes

### Key SQL Concepts Mastered
1. **Window Functions**: RANK(), LAG(), LEAD() with PARTITION BY
2. **CTEs**: Common Table Expressions for complex queries
3. **Aggregations**: GROUP BY with HAVING clauses
4. **Joins**: Multiple table relationships (when schema is normalized)
5. **Subqueries**: Nested queries for complex analysis

### Python Data Analysis Skills
1. **Pandas**: Data manipulation and analysis
2. **SQLAlchemy**: Database connectivity and ORM
3. **Matplotlib/Seaborn**: Statistical visualizations
4. **NetworkX**: Graph analysis and network visualization
5. **Code Organization**: Modular design and documentation

### Best Practices Learned
1. Always validate data before visualization
2. Use meaningful variable names and comments
3. Handle NULL values explicitly in SQL
4. Separate concerns (queries vs. visualization)
5. Document assumptions and business logic

---

## � Quick Reference

### Essential Commands
```bash
# Environment setup
python -m venv .venv && .venv\Scripts\activate && pip install -r requirements.txt

# Complete workflow
python src/load_data.py && python src/analysis.py

# Data validation
python -c "from src.queries import *; print(f'Database has {len(top_movies(1000))} movies')"

# Database inspection  
sqlite3 data/imdb.db ".schema movies"
```

### Development Patterns
```python
# Standard query function template
def custom_analysis():
    """Description of analysis purpose"""
    query = """
    SELECT columns, COUNT(*) as count
    FROM movies 
    WHERE conditions
    GROUP BY columns
    ORDER BY count DESC
    """
    return pd.read_sql(query, con=engine)

# Standard visualization template
df = custom_analysis()
plt.figure(figsize=(12, 8))
sns.barplot(data=df, x='count', y='columns')
plt.title("Analysis Title")
plt.tight_layout()
plt.show()
```

### Project Status
- ✅ **Core ETL Pipeline**: CSV → SQLite database loading
- ✅ **SQL Analysis Engine**: 6+ reusable query functions
- ✅ **Visualization Suite**: Comprehensive charts and plots
- ✅ **Advanced SQL**: Window functions, CTEs, complex aggregations
- ✅ **Production Ready**: Error handling, documentation, modular design

---

*Project completed: September 2025*  
*Demonstrates: Advanced SQL • Python Data Analysis • ETL Pipelines • Data Visualization*