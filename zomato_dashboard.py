"""
Zomato Restaurant Analysis - Streamlit Dashboard
--------------------------------------------------

HOW TO RUN:
    1. Put this file (zomato_dashboard.py) and your subset CSV
       (zomato_subset.csv) in the SAME folder.
    2. Open terminal in that folder and run:
           streamlit run zomato_dashboard.py
    3. The app will look for "zomato_subset.csv" in this same folder.
       (If your file has a different name, change CSV_FILE below.)
"""

import os
import pandas as pd
import streamlit as st
import matplotlib.pyplot as plt
import seaborn as sns

# ==================================================================
# COLORS
# Using the same few colors everywhere so the whole dashboard
# looks like one design, not random colors on every chart.
# ==================================================================
COLOR_PRIMARY = "#E23744"     # red    -> used for ratings
COLOR_SECONDARY = "#2E8B57"   # green  -> used for cost
COLOR_ACCENT = "#1F6FB2"      # blue   -> used for locations
PALETTE_ONLINE_ORDER = {"Yes": "#E23744", "No": "#B0B0B0"}  # red = yes, grey = no

sns.set_style("whitegrid")   # light background with soft grid lines
plt.rcParams["axes.edgecolor"] = "#444444"
plt.rcParams["axes.labelcolor"] = "#333333"
plt.rcParams["text.color"] = "#333333"


# ==================================================================
# SETTINGS
# We find the CSV using the script's own folder path (not the
# folder we run the command from). This way the CSV is always
# found correctly, no matter where you run "streamlit run" from.
# ==================================================================
CSV_FILE = "zomato_subset.csv"          # <-- change this if your file name is different
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
CSV_PATH = os.path.join(BASE_DIR, CSV_FILE)

st.set_page_config(page_title="Zomato Restaurant Analysis", layout="wide", page_icon="🍽️")


# ==================================================================
# LOAD THE DATA
# @st.cache_data means the CSV is only read once and then reused,
# so the app stays fast even when filters change.
# ==================================================================
@st.cache_data
def load_data(path):
    # This subset already comes from cleaned data, so "rate" and
    # "cost_for_two" are already numbers, and there are no missing
    # values left. That's why we don't clean it again here.
    df = pd.read_csv(path)
    return df


# If the CSV is missing, show a simple message instead of crashing.
if not os.path.exists(CSV_PATH):
    st.error(
        f"Could not find **{CSV_FILE}** in this folder:\n\n`{BASE_DIR}`\n\n"
        "Place your subset CSV next to this script and refresh."
    )
    st.stop()

df = load_data(CSV_PATH)
cost_col = "cost_for_two"

# ==================================================================
# TITLE
# ==================================================================
st.title("🍽️ Zomato Restaurant Analysis")
st.caption("Data Analytics Internship Project — Bangalore restaurant listings")

# ==================================================================
# SIDEBAR FILTERS
# These let the user pick a location, online order option, or
# table booking option. Every chart below updates automatically
# based on what is selected here.
# ==================================================================
st.sidebar.header("Filters")

locations = sorted(df["location"].dropna().unique().tolist())
selected_locations = st.sidebar.multiselect("Location", locations)

online_order = st.sidebar.multiselect(
    "Online Order", sorted(df["online_order"].dropna().unique().tolist())
)

book_table = st.sidebar.multiselect(
    "Table Booking", sorted(df["book_table"].dropna().unique().tolist())
)

# Only filter the data if the user actually picked something.
# If nothing is picked, we show all the data.
filtered = df.copy()
if selected_locations:
    filtered = filtered[filtered["location"].isin(selected_locations)]
if online_order:
    filtered = filtered[filtered["online_order"].isin(online_order)]
if book_table:
    filtered = filtered[filtered["book_table"].isin(book_table)]

# ==================================================================
# TOP NUMBERS (KEY METRICS)
# ==================================================================
col1, col2, col3, col4 = st.columns(4)
col1.metric("Total Restaurants", f"{len(filtered):,}")
col2.metric("Avg Rating", f"{filtered['rate'].mean():.2f}" if filtered['rate'].notna().any() else "N/A")
col3.metric("Avg Cost for Two", f"₹{filtered[cost_col].mean():.0f}" if filtered[cost_col].notna().any() else "N/A")
col4.metric("Total Votes", f"{int(filtered['votes'].sum()):,}")

st.divider()

# ==================================================================
# CHART ROW 1: Rating spread & Cost spread
# ==================================================================
c1, c2 = st.columns(2)

with c1:
    st.subheader("Rating Distribution")
    fig, ax = plt.subplots()
    sns.histplot(filtered["rate"].dropna(), bins=20, kde=True, ax=ax,
                 color=COLOR_PRIMARY, edgecolor="white")
    ax.set_xlabel("Rating")
    ax.set_ylabel("Number of Restaurants")
    fig.tight_layout()
    st.pyplot(fig)

with c2:
    st.subheader("Cost for Two Distribution")
    fig, ax = plt.subplots()
    sns.histplot(filtered[cost_col].dropna(), bins=20, kde=True, ax=ax,
                 color=COLOR_SECONDARY, edgecolor="white")
    ax.set_xlabel("Approx Cost (₹)")
    ax.set_ylabel("Number of Restaurants")
    fig.tight_layout()
    st.pyplot(fig)

# ==================================================================
# CHART ROW 2: Top locations & Online order vs rating
# ==================================================================
c3, c4 = st.columns(2)

with c3:
    st.subheader("Top 10 Locations by Restaurant Count")
    top_locations = filtered["location"].value_counts().head(10)
    fig, ax = plt.subplots()
    sns.barplot(x=top_locations.values, y=top_locations.index, ax=ax,
                color=COLOR_ACCENT)
    ax.set_xlabel("Number of Restaurants")
    ax.set_ylabel("")
    fig.tight_layout()
    st.pyplot(fig)

with c4:
    st.subheader("Online Order vs Rating")
    fig, ax = plt.subplots()
    sns.boxplot(
        data=filtered, x="online_order", y="rate", hue="online_order",
        palette=PALETTE_ONLINE_ORDER, legend=False, ax=ax,
    )
    ax.set_xlabel("Online Order Available")
    ax.set_ylabel("Rating")
    fig.tight_layout()
    st.pyplot(fig)

st.divider()

# ==================================================================
# FULL DATA TABLE
# Shows the actual rows behind the charts, so the user can look at
# individual restaurants, not just the summary charts above.
# ==================================================================
st.subheader("Filtered Data")
st.dataframe(filtered, use_container_width=True)

st.caption(f"Showing {len(filtered):,} of {len(df):,} total restaurants.")
