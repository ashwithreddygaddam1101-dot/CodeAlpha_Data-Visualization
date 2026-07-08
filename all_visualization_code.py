import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("dataset/netflix_titles.csv")

# 1. Content Distribution Pie Chart

content_type = df['type'].value_counts()

plt.figure(figsize=(6,5))
content_type.plot(kind='pie', autopct='%1.1f%%')
plt.title("Netflix Content Distribution")
plt.ylabel("")
plt.savefig("visuals/content_distribution_pie.png")
plt.close()

# 2. Top 10 Countries

top_countries = df['country'].dropna().value_counts().head(10)

plt.figure(figsize=(10,6))
top_countries.plot(kind='bar')
plt.title("Top 10 Countries with Most Netflix Content")
plt.xlabel("Country")
plt.ylabel("Number of Titles")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig("visuals/top_10_countries_bar.png")
plt.close()

# 3. Content Growth by Year

content_growth = df['release_year'].value_counts().sort_index()
content_growth = content_growth[content_growth.index >= 2000]

plt.figure(figsize=(12,6))
content_growth.plot(kind='line', marker='o')
plt.title("Netflix Content Growth by Release Year")
plt.xlabel("Release Year")
plt.ylabel("Number of Titles")
plt.grid(True)
plt.tight_layout()
plt.savefig("visuals/content_growth_line.png")
plt.close()

# 4. Ratings Distribution

ratings = df['rating'].value_counts().head(10)

plt.figure(figsize=(10,6))
ratings.plot(kind='bar')
plt.title("Top Netflix Content Ratings")
plt.xlabel("Rating")
plt.ylabel("Number of Titles")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig("visuals/ratings_distribution_bar.png")
plt.close()

# 5. Top 10 Genres

top_genres = df['listed_in'].value_counts().head(10)

plt.figure(figsize=(12,6))
top_genres.plot(kind='bar')
plt.title("Top 10 Genres on Netflix")
plt.xlabel("Genre")
plt.ylabel("Number of Titles")
plt.xticks(rotation=75)
plt.tight_layout()
plt.savefig("visuals/top_10_genres_bar.png")
plt.close()

print("All visualizations created successfully!")