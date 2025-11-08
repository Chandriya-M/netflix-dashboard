import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(page_title="Netflix Dashboard", page_icon="🎬", layout="wide")

st.title("🎬 Netflix Data Insights Dashboard")
st.write("Explore trends and patterns from Netflix content data")
st.write("💡 Made with love by **Chandriya**")
@st.cache_data
def load_data():
    df = pd.read_csv("netflix_titles.csv")
    df.dropna(subset=["type", "country", "release_year"], inplace=True)
    return df

df = load_data()

# Sidebar Filters
st.sidebar.header("🔍 Filter Options")
selected_type = st.sidebar.selectbox("Select Type", ["All", "Movie", "TV Show"])
selected_country = st.sidebar.selectbox("Select Country", ["All"] + sorted(df["country"].dropna().unique().tolist()))

filtered_df = df.copy()
if selected_type != "All":
    filtered_df = filtered_df[filtered_df["type"] == selected_type]
if selected_country != "All":
    filtered_df = filtered_df[filtered_df["country"] == selected_country]

# Genre Distribution
st.subheader("📈 Genre Distribution")
genre_chart = px.bar(
    filtered_df["listed_in"].value_counts().head(10),
    x=filtered_df["listed_in"].value_counts().head(10).index,
    y=filtered_df["listed_in"].value_counts().head(10).values,
    labels={"x": "Genre", "y": "Count"},
    title="Top 10 Genres on Netflix"
)
st.plotly_chart(genre_chart, use_container_width=True)

# Release Year Trend
st.subheader("📅 Content Released Over Years")
year_chart = px.histogram(
    filtered_df,
    x="release_year",
    nbins=30,
    title="Netflix Content Release Trend Over Years"
)
st.plotly_chart(year_chart, use_container_width=True)

# Country-wise Count
st.subheader("🌍 Top Countries Producing Content")
country_chart = px.bar(
    filtered_df["country"].value_counts().head(10),
    x=filtered_df["country"].value_counts().head(10).index,
    y=filtered_df["country"].value_counts().head(10).values,
    labels={"x": "Country", "y": "Count"},
)
st.plotly_chart(country_chart, use_container_width=True)

st.success("Dashboard ready! Explore Netflix trends interactively.")
