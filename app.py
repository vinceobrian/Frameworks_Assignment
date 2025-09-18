# app.py
"""
CORD-19 Data Explorer (Streamlit App)
-----------------------------------
Interactive dashboard to explore the COVID-19 metadata dataset.
"""

import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load data
@st.cache_data
def load_data():
    df = pd.read_csv("data/metadata.csv")
    df["publish_time"] = pd.to_datetime(df["publish_time"], errors="coerce")
    df["year"] = df["publish_time"].dt.year
    return df.dropna(subset=["title", "publish_time"])

df = load_data()

st.title("COVID-19 Data Explorer")
st.write("A simple dashboard to explore COVID-19 research papers from the COVID-19 dataset.")

# Filter by year range
min_year, max_year = int(df["year"].min()), int(df["year"].max())
year_range = st.slider("Select year range", min_year, max_year, (2020, 2021))
filtered_df = df[(df["year"] >= year_range[0]) & (df["year"] <= year_range[1])]

st.write(f"Showing {len(filtered_df)} papers between {year_range[0]} and {year_range[1]}.")

# Visualization: Publications per year
st.subheader("Publications by Year")
papers_per_year = filtered_df["year"].value_counts().sort_index()

fig, ax = plt.subplots()
sns.barplot(x=papers_per_year.index, y=papers_per_year.values, ax=ax)
ax.set_xlabel("Year")
ax.set_ylabel("Number of Papers")
ax.set_title("Number of Publications per Year")
st.pyplot(fig)

# Top Journals
st.subheader("Top 10 Journals")
top_journals = filtered_df["journal"].value_counts().head(10)

fig, ax = plt.subplots()
sns.barplot(y=top_journals.index, x=top_journals.values, ax=ax)
ax.set_xlabel("Number of Papers")
ax.set_ylabel("Journal")
ax.set_title("Top 10 Journals")
st.pyplot(fig)

# Display sample of the data
st.subheader("Sample Data")
st.dataframe(filtered_df[["title", "authors", "journal", "publish_time"]].head(20))

