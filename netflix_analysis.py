import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# -------------------------------
# Load Dataset
# -------------------------------
data = pd.read_csv("netflix_titles.csv", encoding="latin-1")

# Remove empty columns
data = data.loc[:, ~data.columns.str.contains('^Unnamed')]

print("Dataset Preview:")
print(data.head())

print("\nDataset Information:")
print(data.info())

# -------------------------------
# 1. Movies vs TV Shows
# -------------------------------
print("\nContent Distribution:")
content_count = data["type"].value_counts()
print(content_count)

sns.countplot(x="type", data=data)
plt.title("Movies vs TV Shows on Netflix")
plt.xlabel("Type")
plt.ylabel("Count")
plt.show()

# -------------------------------
# 2. Top 10 Countries Producing Content
# -------------------------------
top_countries = data["country"].value_counts().head(10)

print("\nTop 10 Countries:")
print(top_countries)

top_countries.plot(kind="bar")
plt.title("Top 10 Countries Producing Netflix Content")
plt.xlabel("Country")
plt.ylabel("Number of Titles")
plt.show()

# -------------------------------
# 3. Content Added Over Years
# -------------------------------
data["date_added"] = pd.to_datetime(data["date_added"], errors="coerce")

data["year_added"] = data["date_added"].dt.year

data["year_added"].value_counts().sort_index().plot()

plt.title("Netflix Content Added Over Years")
plt.xlabel("Year")
plt.ylabel("Number of Titles")
plt.show()

# -------------------------------
# 4. Most Common Genres
# -------------------------------
genres = data["listed_in"].str.split(",", expand=True).stack()

top_genres = genres.value_counts().head(10)

print("\nTop Genres:")
print(top_genres)

top_genres.plot(kind="bar")

plt.title("Top 10 Genres on Netflix")
plt.xlabel("Genre")
plt.ylabel("Count")
plt.show()

# -------------------------------
# 5. Rating Distribution
# -------------------------------
data["rating"].value_counts().plot(kind="bar")

plt.title("Netflix Content Ratings")
plt.xlabel("Rating")
plt.ylabel("Count")
plt.show()