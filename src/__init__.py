# src/__init__.py - Makes src a proper Python package
from .queries import top_movies, genre_avg_revenue, director_success, yearly_trend, rating_vs_revenue
from .analysis import *  # If you want to expose analysis functions

__all__ = ['top_movies', 'genre_avg_revenue', 'director_success', 'yearly_trend', 'rating_vs_revenue']