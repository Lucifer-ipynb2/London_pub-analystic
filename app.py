# ==============================
# 📊 Streamlit Dashboard for Open Pubs Dataset
# ==============================

import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px

# ------------------------------
# Load Data
# ------------------------------
@st.cache_data
def load_data():
    cols = ["id","fsa_id","name","address","postcode",
            "easting","northing","latitude","longitude","local_authority"]
    df = pd.read_csv("open_pubs.csv", names=cols, header=0)
    df.replace("\\N", np.nan, inplace=True)
    df["latitude"] = pd.to_numeric(df["latitude"], errors='coerce')
    df["longitude"] = pd.to_numeric(df["longitude"], errors='coerce')
    return df


df = load_data()

# ------------------------------
# Sidebar Filters
# ------------------------------
st.sidebar.title("Filters")

selected_authority = st.sidebar.multiselect(
    "Select Local Authority",
    options=df["local_authority"].dropna().unique(),
    default=df["local_authority"].dropna().unique()[:5]
)

filtered_df = df[df["local_authority"].isin(selected_authority)]

# ------------------------------
# Main Dashboard
# ------------------------------
st.title("🍺 Open Pubs Data Dashboard")

# KPI Metrics
col1, col2, col3 = st.columns(3)

col1.metric("Total Pubs", len(filtered_df))
col2.metric("Unique Areas", filtered_df["local_authority"].nunique())
col3.metric("Unique Pub Names", filtered_df["name"].nunique())

# ------------------------------
# Top Local Authorities
# ------------------------------
st.subheader("Top Areas with Most Pubs")

top_areas = filtered_df["local_authority"].value_counts().head(10).reset_index()
top_areas.columns = ["Area", "Count"]

fig1 = px.bar(top_areas, x="Area", y="Count", title="Top 10 Areas")
st.plotly_chart(fig1, use_container_width=True)

# ------------------------------
# Most Common Pub Names
# ------------------------------
st.subheader("Most Common Pub Names")

top_names = filtered_df["name"].value_counts().head(10).reset_index()
top_names.columns = ["Name", "Count"]

fig2 = px.bar(top_names, x="Name", y="Count", title="Top Pub Names")
st.plotly_chart(fig2, use_container_width=True)

# ------------------------------
# Map Visualization
# ------------------------------
st.subheader("Pub Locations Map")

map_df = filtered_df.dropna(subset=["latitude", "longitude"])

fig3 = px.scatter_mapbox(
    map_df,
    lat="latitude",
    lon="longitude",
    hover_name="name",
    zoom=5,
    height=500
)

fig3.update_layout(mapbox_style="open-street-map")
st.plotly_chart(fig3, use_container_width=True)

# ------------------------------
# Postcode Analysis
# ------------------------------
st.subheader("Postcode Distribution")

filtered_df["postcode_area"] = filtered_df["postcode"].astype(str).str[:2]

postcode_counts = filtered_df["postcode_area"].value_counts().head(10).reset_index()
postcode_counts.columns = ["Postcode Area", "Count"]

fig4 = px.pie(postcode_counts, names="Postcode Area", values="Count", title="Top Postcode Areas")
st.plotly_chart(fig4, use_container_width=True)

# ------------------------------
# Raw Data View
# ------------------------------
st.subheader("Raw Data")
st.dataframe(filtered_df.head(100))

# ==============================
# Run Command:
# streamlit run app.py
# ==============================