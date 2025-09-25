# STEP 1: Import required libraries for data loading
import pandas as pd  # For CSV reading and data manipulation
from sqlalchemy import create_engine  # For database connectivity
import os

# STEP 2: Setup file paths using absolute paths (works from any directory)
# Get the directory of this script and construct absolute paths
script_dir = os.path.dirname(os.path.abspath(__file__))
csv_path = os.path.join(script_dir, "..", "data", "imdb.csv")  # Source CSV file
db_path = os.path.join(script_dir, "..", "data", "imdb.db")    # Target database file

# STEP 3: Load CSV data into pandas DataFrame
print(f"Loading data from: {csv_path}")
df = pd.read_csv(csv_path)
print(f"Loaded {len(df)} rows and {len(df.columns)} columns")

# STEP 4: Create database connection
engine = create_engine(f"sqlite:///{db_path}", echo = False)

# STEP 5: Load DataFrame into SQLite database table
# if_exists="replace" will overwrite existing table
# index=False prevents pandas index from becoming a column
print(f"Saving data to database: {db_path}")
df.to_sql("movies", con=engine, if_exists="replace", index = False)

# STEP 6: Verify the data was loaded successfully
print("Data loaded to database. Here are the first 5 rows:")
