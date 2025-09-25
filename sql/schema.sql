-- Dimension tables
CREATE TABLE directors (
    director_id INTEGER PRIMARY KEY AUTOINCREMENT,
    "Director" TEXT UNIQUE NOT NULL
);

CREATE TABLE actors (
    actor_id INTEGER PRIMARY KEY AUTOINCREMENT,
    "Actor_Name" TEXT UNIQUE NOT NULL
)

CREATE TABLE genre (
    genre_id INTEGER PRIMARY KEY AUTOINCREMENT,
    "Genre" TEXT UNIQUE NOT NULL
);

-- Fact table
CREATE TABLE movies (
    movie_id INTEGER PRIMARY KEY AUTOINCREMENT,
    "Rank" INTEGER,
    "Title" TEXT NOT NULL,
    "Description" TEXT,
    director_id INTEGER,
    "Year" INTEGER CHECK("Year" >= 1888),
    "Runtime (Minutes)" INTEGER CHECK("Runtime (Minutes)" > 0),
    "Rating" REAL CHECK("Rating" BETWEEN 0 AND 10),
    "Votes" INTEGER CHECK("Votes" >= 0),
    "Revenue (Millions)" REAL CHECK("Revenue (Millions)" >= 0),
    "Metascore" REAL CHECK("Metascore" BETWEEN 0 AND 100),
    FOREIGN KEY (director_id) REFERENCES directors(director_id)
);

-- Junction table for many-to-many relationship between movies and actors
CREATE TABLE movie_genres (
    movie_id INTEGER,
    genre_id INTEGER,
    PRIMARY KEY (movie_id, genre_id),
    FOREIGN KEY (movie_id) REFERENCES movies(movie_id),
    FOREIGN KEY (genre_id) REFERENCES genre(genre_id)
);

CREATE TABLE movie_actors (
    movie_id INTEGER,
    actor_id INTEGER,
    PRIMARY KEY (movie_id, actor_id),
    FOREIGN KEY (movie_id) REFERENCES movies(movie_id),
    FOREIGN KEY (actor_id) REFERENCES actors(actor_id)
);
