import streamlit as st
import pandas as pd
import numpy as np
import seaborn as sns
import matplotlib.pyplot as plt

st.set_page_config(page_title="IMDb Movie Ratings Dashboard", layout="wide")
sns.set_style("whitegrid")

# Load Dataset (local pre-uploaded CSV)
@st.cache_data
def load_data():
    return pd.read_csv("IMDB-Movie-Data.csv")

df = load_data()

# --------------------- Data Cleaning ---------------------
df.columns = df.columns.str.strip()
df = df.dropna(subset=["Rating", "Title"])
df["Rating"] = pd.to_numeric(df["Rating"], errors="coerce")
df = df.dropna(subset=["Rating"])

df["Genre"] = df["Genre"].fillna("Unknown")
df = df[(df["Rating"] >= 0) & (df["Rating"] <= 10)]
df.reset_index(drop=True, inplace=True)

# Summary Stats
mean_rating = df["Rating"].mean()
median_rating = df["Rating"].median()
mode_rating = df["Rating"].mode()[0]

# Top Movies
df_top = df[df["Votes"] >= 100000]
top_movies = df_top.sort_values(by="Rating", ascending=False).head(10)

# Genre Ratings
df_genres = df.copy()
df_genres["Genre"] = df_genres["Genre"].str.split(",")
df_genres = df_genres.explode("Genre")
df_genres["Genre"] = df_genres["Genre"].str.strip()
genre_ratings = df_genres.groupby("Genre")["Rating"].mean().sort_values(ascending=False)

# --------------------- Streamlit UI ---------------------
st.title("🎬 IMDb Movie Ratings Dashboard")
st.write("Interactive Analysis of IMDB Movie Dataset using Streamlit")

# Summary Cards
col1, col2, col3 = st.columns(3)
col1.metric("📊 Mean Rating", f"{mean_rating:.2f}")
col2.metric("⚖ Median Rating", f"{median_rating:.2f}")
col3.metric("⭐ Mode Rating", f"{mode_rating:.2f}")

st.markdown("---")

# Rating Distribution
st.subheader("Rating Distribution")
fig1, ax1 = plt.subplots(figsize=(7,4))
sns.histplot(df["Rating"], bins=20, kde=True, ax=ax1)
ax1.set_xlabel("Rating")
ax1.set_ylabel("Movie Count")
st.pyplot(fig1)

# Box Plot
st.subheader("Rating Spread")
fig2, ax2 = plt.subplots(figsize=(6,3))
sns.boxplot(x=df["Rating"], ax=ax2)
st.pyplot(fig2)

st.markdown("---")

# Top Movies Table
st.subheader("🏆 Top 10 Highest Rated Movies (≥100k votes)")
st.dataframe(top_movies[["Title","Rating","Votes"]], use_container_width=True)

# Genre Chart
st.subheader("🎭 Top 10 Genres by Average Rating")
fig3, ax3 = plt.subplots(figsize=(8,4))
genre_ratings.head(10).plot(kind="bar", ax=ax3)
ax3.set_ylabel("Avg Rating")
ax3.set_xlabel("Genre")
plt.xticks(rotation=45)
st.pyplot(fig3)

# Raw Data
with st.expander("📂 View Raw Dataset"):
    st.dataframe(df, use_container_width=True)

