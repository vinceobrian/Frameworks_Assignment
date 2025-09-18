# analysis.py
"""
COVID-19 Metadata Analysis
-------------------------
This script loads, cleans, and analyzes the CORD-19 metadata.csv dataset,
and generates basic visualizations for insights.
"""

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from collections import Counter
from wordcloud import WordCloud

# -----------------------------
# 1. Load the Dataset
# -----------------------------
print("Loading dataset...")
df = pd.read_csv("data/metadata.csv")

print("\n--- BASIC INFO ---")
print(df.info())
print("\nFirst 5 rows:")
print(df.head())
print("\nMissing values per column:")
print(df.isnull().sum())

# -----------------------------
# 2. Data Cleaning
# -----------------------------
print("\nCleaning dataset...")
df_clean = df.dropna(subset=["title", "abstract", "publish_time"])
df_clean["publish_time"] = pd.to_datetime(df_clean["publish_time"], errors="coerce")
df_clean["year"] = df_clean["publish_time"].dt.year
df_clean["abstract_word_count"] = df_clean["abstract"].fillna("").apply(lambda x: len(x.split()))

# -----------------------------
# 3. Analysis
# -----------------------------
print("\nGenerating statistics...")
papers_per_year = df_clean["year"].value_counts().sort_index()
top_journals = df_clean["journal"].value_counts().head(10)

print("\nPapers per year:\n", papers_per_year)
print("\nTop Journals:\n", top_journals)

# -----------------------------
# 4. Visualizations
# -----------------------------
sns.set_style("whitegrid")

# Plot publications by year
plt.figure(figsize=(10, 5))
sns.barplot(x=papers_per_year.index, y=papers_per_year.values)
plt.title("Publications by Year")
plt.xlabel("Year")
plt.ylabel("Number of Papers")
plt.tight_layout()
plt.savefig("publications_by_year.png")
plt.show()

# Plot top journals
plt.figure(figsize=(10, 5))
sns.barplot(y=top_journals.index, x=top_journals.values)
plt.title("Top 10 Journals Publishing COVID-19 Research")
plt.xlabel("Number of Papers")
plt.ylabel("Journal")
plt.tight_layout()
plt.savefig("top_journals.png")
plt.show()

# Word cloud for paper titles
title_words = " ".join(df_clean["title"].dropna())
wordcloud = WordCloud(width=1000, height=500, background_color="white").generate(title_words)

plt.figure(figsize=(10, 5))
plt.imshow(wordcloud, interpolation="bilinear")
plt.axis("off")
plt.title("Most Frequent Words in Titles")
plt.tight_layout()
plt.savefig("title_wordcloud.png")
plt.show()

print("\nAnalysis complete! Visualizations saved as PNG files.")



