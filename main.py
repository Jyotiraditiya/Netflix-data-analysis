import pandas as pd
import matplotlib.pyplot as plt

# Load dataset
df = pd.read_csv("netflix_titles.csv")

# Show first 5 rows
print(df.head())

# Count content types
type_counts = df['type'].value_counts()

print(type_counts)

# Pie chart
plt.pie(type_counts,
        labels=type_counts.index,
        autopct='%1.1f%%')

plt.title("Netflix Content Distribution")

plt.show()
import pandas as pd
import matplotlib.pyplot as plt

# Load dataset
df = pd.read_csv("netflix_titles.csv")

# Show first 5 rows
print(df.head())

# Count content types
type_counts = df['type'].value_counts()

print(type_counts)

# Pie chart
plt.pie(type_counts,
        labels=type_counts.index,
        autopct='%1.1f%%')

plt.title("Netflix Content Distribution")

plt.show()# Top 10 countries
top_countries = df['country'].value_counts().head(10)

plt.figure(figsize=(10,5))

plt.bar(top_countries.index, top_countries.values)

plt.title("Top 10 Countries Producing Netflix Content")
plt.xlabel("Country")
plt.ylabel("Content Count")

plt.xticks(rotation=45)

plt.show()# Release trend
release_year = df['release_year'].value_counts().sort_index()

plt.figure(figsize=(12,5))

plt.plot(release_year.index, release_year.values)

plt.title("Netflix Release Trend")
plt.xlabel("Year")
plt.ylabel("Number of Releases")

plt.show()# Top genres
genres = df['listed_in'].str.split(', ').explode()

top_genres = genres.value_counts().head(10)

plt.figure(figsize=(12,5))

plt.bar(top_genres.index, top_genres.values)

plt.xticks(rotation=45)

plt.title("Top Genres on Netflix")

plt.show()