# STEP 1: Import required libraries for data visualization and analysis
import matplotlib.pyplot as plt  # For creating static plots
import seaborn as sns  # For statistical visualizations
from queries import top_movies, genre_avg_revenue, director_success, yearly_trend, rating_vs_revenue, get_actor_data
import os
from itertools import combinations  # For actor network analysis
import networkx as nx  # For network graph creation
import pandas as pd

# STEP 2: Create visualizations for different analyses

# ANALYSIS 1: Top Movies Analysis
# Get top 10 movies data from database
df_top = top_movies(10)
# Create horizontal bar plot showing movie ratings
sns.barplot(data=df_top, x='Rating', y='Title', hue='Title', palette='Set2', legend=False)
plt.title("Top 10 Movies by Rating")
plt.show()

# ANALYSIS 2: Revenue by Genre Analysis  
# Get average revenue data by genre, limit to top 15 for readability
top_genre = genre_avg_revenue().head(15)
# Create horizontal bar plot for genre revenue comparison
sns.barplot(data=top_genre, x='avg_revenue', y='Genre', hue='Genre', palette='viridis', legend=False)
plt.title("Top 15 Genres by Average Revenue")
plt.xlabel("Average Revenue (Millions)")
plt.ylabel("Genre")
plt.show()

# ANALYSIS 3: Director Success Analysis
# Get data for top performing directors
df_director = director_success()
# Create horizontal bar plot showing director performance
sns.barplot(data=df_director, x='avg_rating', y='Director', hue='Director', palette='rocket', legend=False)
plt.title("Top 10 Directors by Average Rating")
plt.xlabel("Average Rating")
plt.ylabel("Director")
plt.show()

# ANALYSIS 4: Yearly Trend Analysis
# Get yearly trend data for revenue analysis
df_yearly = yearly_trend()
# Create line plot to show revenue trends over time
sns.lineplot(data=df_yearly, x='Year', y='avg_revenue', marker='o')
plt.title("Yearly Revenue Trend")
plt.xlabel("Year")
plt.ylabel("Average Revenue (Millions)")
plt.xticks(rotation=45)
plt.show()


import pandas as pd
import networkx as nx
import matplotlib.pyplot as plt
from itertools import combinations
from collections import Counter

def actor_collaboration_network_simple():
    """Simple and reliable Actor Collaboration Network Visualization"""
    print("Loading actor data...")
    try:
        df = get_actor_data()
    except NameError:
        print("Error: get_actor_data function not found. Skipping network analysis.")
        return
    except Exception as e:
        print(f"Error loading actor data: {e}")
        return
        
    edges = []
    
    # Build collaboration edges
    for _, row in df.iterrows():
        if pd.notna(row['Actors']):
            actor_list = [a.strip() for a in row['Actors'].split(',')]
            if len(actor_list) > 1:
                for pair in combinations(actor_list, 2):
                    edges.append(pair)
    
    if not edges:
        print("No actor collaborations found in the data")
        return
    
    print(f"Found {len(edges)} total collaborations")
    
    # Count edge weights (how many times actors worked together)
    edge_counts = Counter(edges)
    
    # Create graph
    G = nx.Graph()
    for (actor1, actor2), weight in edge_counts.items():
        G.add_edge(actor1, actor2, weight=weight)
    
    print(f"Network has {len(G.nodes())} actors and {len(G.edges())} unique collaborations")
    
    # Filter to most connected actors for cleaner visualization
    degree_dict = dict(G.degree())
    top_actors = sorted(degree_dict.items(), key=lambda x: x[1], reverse=True)[:25]
    top_actor_names = [actor for actor, _ in top_actors]
    G_filtered = G.subgraph(top_actor_names)
    
    print(f"Showing top {len(G_filtered.nodes())} most connected actors")
    
    # Create visualization
    plt.figure(figsize=(16, 12))
    
    # Use spring layout for natural clustering
    pos = nx.spring_layout(G_filtered, k=2, iterations=50, seed=42)
    
    # Node sizes based on number of collaborations
    node_sizes = [G_filtered.degree(node) * 100 for node in G_filtered.nodes()]
    
    # Edge widths based on collaboration frequency
    edge_weights = []
    for u, v in G_filtered.edges():
        weight = G_filtered[u][v].get('weight', 1)
        edge_weights.append(weight * 2)
    
    # Draw the network
    nx.draw_networkx_nodes(G_filtered, pos, 
                          node_size=node_sizes,
                          node_color='lightblue', 
                          alpha=0.8)
    
    nx.draw_networkx_edges(G_filtered, pos,
                          width=edge_weights,
                          edge_color='gray',
                          alpha=0.6)
    
    nx.draw_networkx_labels(G_filtered, pos,
                           font_size=10,
                           font_weight='bold')
    
    plt.title("Actor Collaboration Network - Top 25 Most Connected Actors\n(Node size = # collaborations, Edge thickness = frequency)", fontsize=14, pad=20)
    plt.axis('off')
    plt.tight_layout()
    plt.show()
    
    # Show statistics
    print("\nTop 10 Most Connected Actors:")
    for i, (actor, connections) in enumerate(top_actors[:10], 1):
        print(f"{i:2d}. {actor:<30} ({connections} collaborations)")
    
    print("\nTop 10 Most Frequent Collaborations:")
    top_pairs = sorted(edge_counts.items(), key=lambda x: x[1], reverse=True)[:10]
    for i, ((actor1, actor2), count) in enumerate(top_pairs, 1):
        print(f"{i:2d}. {actor1} & {actor2}: {count} films")

# Run the simple actor collaboration network analysis
print("=" * 60)
print("ACTOR COLLABORATION NETWORK ANALYSIS")
print("=" * 60)
actor_collaboration_network_simple()

# ANALYSIS 6: Advanced SQL Query Visualizations
print("Generating advanced SQL query visualizations...")

# Import advanced query functions
from queries import avg_revenue_by_genre, yoy_revenue_growth

# Visualize Average Revenue by Genre (Limit to top genres for readability)
print("Creating Average Revenue by Genre chart...")
try:
    df_genre_revenue = avg_revenue_by_genre()
    if not df_genre_revenue.empty:
        # Limit to top 12 genres for better readability
        df_genre_revenue_top = df_genre_revenue.head(12)
        plt.figure(figsize=(12, 8))
        # Fix seaborn warning by using hue properly
        sns.barplot(data=df_genre_revenue_top, x='avg_revenue', y='Genre', hue='Genre', palette='mako', legend=False)
        plt.title("Top 12 Genres by Average Revenue", fontsize=16, fontweight='bold')
        plt.xlabel("Average Revenue (Millions USD)", fontsize=12)
        plt.ylabel("Genre", fontsize=12)
        plt.tight_layout()
        plt.show()
    else:
        print("No data available for genre revenue")
except Exception as e:
    print(f"Error in genre revenue: {e}")

# Visualize Year-over-Year Revenue Growth
print("Creating Year-over-Year Growth chart...")
try:
    df_yoy_growth = yoy_revenue_growth()
    if not df_yoy_growth.empty:
        # Filter out rows with null growth values
        df_yoy_clean = df_yoy_growth.dropna(subset=['yoy_growth'])
        plt.figure(figsize=(12, 6))
        sns.lineplot(data=df_yoy_clean, x='Year', y='yoy_growth', marker='o', linewidth=2, markersize=6)
        plt.title("Year-over-Year Revenue Growth", fontsize=16, fontweight='bold')
        plt.xlabel("Year", fontsize=12)
        plt.ylabel("YoY Growth (%)", fontsize=12)
        plt.xticks(rotation=45)
        plt.grid(True, alpha=0.3)
        plt.axhline(y=0, color='red', linestyle='--', alpha=0.7)  # Add zero line
        plt.tight_layout()
        plt.show()
    else:
        print("No data available for year-over-year growth")
except Exception as e:
    print(f"Error in YoY growth: {e}")

print("Advanced visualizations completed!")



