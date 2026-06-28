"""
=============================================================================
Exploratory Data Analysis (EDA) — Twitter Engagement Analytics Dashboard
=============================================================================

This script performs a beginner-friendly exploratory analysis on the
Twitter engagement dataset.  It prints summary statistics, distributions,
and group-level aggregations, then saves six PNG visualisation charts
to the /screenshots/ folder.

Author : Auto-generated EDA script
Dataset: data/raw/twitter_engagement_data.csv  (5 000 records, 24 columns)
"""

# ---------------------------------------------------------------------------
# 0.  Imports & Matplotlib configuration
# ---------------------------------------------------------------------------
import pandas as pd                # Data manipulation
import numpy as np                 # Numeric helpers
import os                          # File-path handling

# ── Matplotlib: use the non-interactive Agg backend so the script can run
#    headlessly (e.g. in a server or CI environment). ──
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import matplotlib.font_manager as fm

# Load the DejaVu Sans font so all characters (including minus signs) render
# correctly even without a display server.
fm.fontManager.addfont('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf')
plt.rcParams['font.sans-serif'] = ['DejaVu Sans']
plt.rcParams['axes.unicode_minus'] = False

# ---------------------------------------------------------------------------
# 1.  Load the CSV dataset
# ---------------------------------------------------------------------------
# Build paths relative to this script's parent directory (the project root).
SCRIPT_DIR  = os.path.dirname(os.path.abspath(__file__))
PROJECT_DIR = os.path.dirname(SCRIPT_DIR)
DATA_PATH   = os.path.join(PROJECT_DIR, "data", "raw", "twitter_engagement_data.csv")
SCREEN_DIR  = os.path.join(PROJECT_DIR, "screenshots")

# Make sure the screenshots folder exists before we try to save anything.
os.makedirs(SCREEN_DIR, exist_ok=True)

print("=" * 70)
print("  TWITTER ENGAGEMENT — EXPLORATORY DATA ANALYSIS")
print("=" * 70)

# Read the CSV into a pandas DataFrame.  parse_dates lets pandas convert the
# Tweet_Date column from strings to datetime objects automatically.
df = pd.read_csv(DATA_PATH, parse_dates=["Tweet_Date"])

print(f"\nDataset loaded successfully!")
print(f"  Shape : {df.shape[0]} rows x {df.shape[1]} columns")
print(f"  File  : {DATA_PATH}\n")

# ---------------------------------------------------------------------------
# 2.  Descriptive statistics for all numeric columns
# ---------------------------------------------------------------------------
print("-" * 70)
print("  2.  DESCRIPTIVE STATISTICS (all numeric columns)")
print("-" * 70)
# df.describe() returns count, mean, std, min, 25%, 50%, 75%, max for every
# column that pandas recognises as numeric.
print(df.describe().to_string())
print()  # blank line for readability

# ---------------------------------------------------------------------------
# 3.  Distribution of Tweet_Category (counts + percentages)
# ---------------------------------------------------------------------------
print("-" * 70)
print("  3.  TWEET CATEGORY DISTRIBUTION")
print("-" * 70)
# value_counts() gives us the raw count per category.
# normalize=True converts those counts to proportions (0-1), which we
# multiply by 100 for a human-readable percentage.
category_counts = df["Tweet_Category"].value_counts()
category_pct    = df["Tweet_Category"].value_counts(normalize=True) * 100

# Combine count and percentage into one clean table.
category_df = pd.DataFrame({
    "Count": category_counts,
    "Percentage (%)": category_pct.round(2)
})
print(category_df.to_string())
print()

# ---------------------------------------------------------------------------
# 4.  Distribution of boolean flags: Has_Media, Has_Link, Has_Hashtag
# ---------------------------------------------------------------------------
print("-" * 70)
print("  4.  BOOLEAN FLAG DISTRIBUTIONS")
print("-" * 70)
for col in ["Has_Media", "Has_Link", "Has_Hashtag"]:
    counts = df[col].value_counts()
    pcts   = df[col].value_counts(normalize=True) * 100
    flag_df = pd.DataFrame({"Count": counts, "Percentage (%)": pcts.round(2)})
    print(f"\n  {col}:")
    print(flag_df.to_string())

print()  # trailing blank line

# ---------------------------------------------------------------------------
# 5.  Monthly tweet counts & average engagement rate
# ---------------------------------------------------------------------------
print("-" * 70)
print("  5.  MONTHLY TWEET COUNTS & AVG ENGAGEMENT RATE")
print("-" * 70)

# Extract a 'Month' column (format "YYYY-MM") from the parsed Tweet_Date.
# .dt.to_period('M') converts each timestamp to a month-period object;
# .astype(str) turns it into a sortable string like "2024-01".
df["Month"] = df["Tweet_Date"].dt.to_period("M").astype(str)

# Group by the new Month column and compute two aggregates:
#   - count of Tweet_ID  → how many tweets were posted that month
#   - mean of Engagement_Rate → average engagement rate that month
monthly_stats = (
    df.groupby("Month")
    .agg(
        Tweet_Count=("Tweet_ID", "count"),
        Avg_Engagement_Rate=("Engagement_Rate", "mean")
    )
    .round(2)
)

print(monthly_stats.to_string())
print()

# ---------------------------------------------------------------------------
# 6.  Top 10 users by total engagements
# ---------------------------------------------------------------------------
print("-" * 70)
print("  6.  TOP 10 USERS BY TOTAL ENGAGEMENTS")
print("-" * 70)
# Group rows by the user's profile name, sum the Engagements column, then
# sort from highest to lowest and grab the first 10.
top_users = (
    df.groupby("User_Profile")["Engagements"]
    .sum()
    .sort_values(ascending=False)
    .head(10)
    .reset_index()
    .rename(columns={"Engagements": "Total_Engagements"})
)
print(top_users.to_string(index=False))
print()

# ---------------------------------------------------------------------------
# 7.  Avg engagement rate: Has_Media  (True vs False)
# ---------------------------------------------------------------------------
print("-" * 70)
print("  7.  AVG ENGAGEMENT RATE BY HAS_MEDIA")
print("-" * 70)
media_engagement = (
    df.groupby("Has_Media")["Engagement_Rate"]
    .mean()
    .round(2)
)
print(media_engagement.to_string())
print()

# ---------------------------------------------------------------------------
# 8.  Avg engagement rate: Has_Hashtag  (True vs False)
# ---------------------------------------------------------------------------
print("-" * 70)
print("  8.  AVG ENGAGEMENT RATE BY HAS_HASHTAG")
print("-" * 70)
hashtag_engagement = (
    df.groupby("Has_Hashtag")["Engagement_Rate"]
    .mean()
    .round(2)
)
print(hashtag_engagement.to_string())
print()

# ===========================================================================
# SECTION B — VISUALISATIONS  (6 PNG charts saved to /screenshots/)
# ===========================================================================
print("=" * 70)
print("  GENERATING VISUALISATIONS")
print("=" * 70)

# Helper: full path for a chart file name.
def chart_path(filename: str) -> str:
    return os.path.join(SCREEN_DIR, filename)

# ---------------------------------------------------------------------------
# Chart (a) — Engagement Rate Distribution (histogram)
# ---------------------------------------------------------------------------
print("  [a] Creating engagement_rate_distribution.png ...")

fig, ax = plt.subplots(constrained_layout=True)
ax.hist(df["Engagement_Rate"], bins=50, color="blue", edgecolor="black", linewidth=0.5)
ax.set_title("Distribution of Engagement Rate (%)")
ax.set_xlabel("Engagement Rate (%)")
ax.set_ylabel("Frequency")
fig.savefig(chart_path("engagement_rate_distribution.png"), dpi=150)
plt.close(fig)
print("       -> saved.")

# ---------------------------------------------------------------------------
# Chart (b) — Tweet Distribution by Category (horizontal bar chart)
# ---------------------------------------------------------------------------
print("  [b] Creating category_distribution.png ...")

# Count tweets per category and sort ascending so the longest bar is at the
# top of the horizontal bar chart.
cat_order = df["Tweet_Category"].value_counts().sort_values(ascending=True)

fig, ax = plt.subplots(constrained_layout=True)
ax.barh(cat_order.index, cat_order.values, color="teal", edgecolor="black", linewidth=0.5)
ax.set_title("Tweet Distribution by Category")
ax.set_xlabel("Number of Tweets")
fig.savefig(chart_path("category_distribution.png"), dpi=150)
plt.close(fig)
print("       -> saved.")

# ---------------------------------------------------------------------------
# Chart (c) — Monthly Average Engagement Rate Trend (line chart)
# ---------------------------------------------------------------------------
print("  [c] Creating monthly_engagement_trend.png ...")

# Re-use the monthly_stats DataFrame computed in section 5 above.
fig, ax = plt.subplots(constrained_layout=True)
ax.plot(
    monthly_stats.index,
    monthly_stats["Avg_Engagement_Rate"],
    color="red",
    marker="o",
    linewidth=2,
    markersize=6,
)
ax.set_title("Monthly Average Engagement Rate Trend")
ax.set_xlabel("Month")
ax.set_ylabel("Avg Engagement Rate (%)")
# Rotate x-axis labels so they don't overlap.
plt.setp(ax.get_xticklabels(), rotation=45, ha="right")
fig.savefig(chart_path("monthly_engagement_trend.png"), dpi=150)
plt.close(fig)
print("       -> saved.")

# ---------------------------------------------------------------------------
# Chart (d) — Engagement Rate: Media vs No Media (box plot)
# ---------------------------------------------------------------------------
print("  [d] Creating media_vs_engagement.png ...")

# Split the engagement rates into two groups based on Has_Media.
media_true  = df.loc[df["Has_Media"] == True,  "Engagement_Rate"]
media_false = df.loc[df["Has_Media"] == False, "Engagement_Rate"]

fig, ax = plt.subplots(constrained_layout=True)
ax.boxplot(
    [media_false, media_true],
    tick_labels=["False", "True"],
    patch_artist=True,
    boxprops=dict(facecolor="lightblue", color="black"),
    medianprops=dict(color="black"),
)
ax.set_title("Engagement Rate: Media vs No Media")
ax.set_xlabel("Has Media")
ax.set_ylabel("Engagement Rate (%)")
fig.savefig(chart_path("media_vs_engagement.png"), dpi=150)
plt.close(fig)
print("       -> saved.")

# ---------------------------------------------------------------------------
# Chart (e) — Impressions vs Engagements (scatter plot)
# ---------------------------------------------------------------------------
print("  [e] Creating impressions_vs_engagements.png ...")

fig, ax = plt.subplots(constrained_layout=True)
ax.scatter(
    df["Impressions"],
    df["Engagements"],
    alpha=0.3,
    s=10,          # small point size
    color="blue",
    edgecolors="none",
)
ax.set_title("Impressions vs Engagements")
ax.set_xlabel("Impressions")
ax.set_ylabel("Engagements")
fig.savefig(chart_path("impressions_vs_engagements.png"), dpi=150)
plt.close(fig)
print("       -> saved.")

# ---------------------------------------------------------------------------
# Chart (f) — Average Engagement Rate by Category (bar chart, descending)
# ---------------------------------------------------------------------------
print("  [f] Creating top_categories_engagement.png ...")

# Compute average engagement rate per category and sort descending so the
# highest-engagement category appears first (leftmost).
cat_engagement = (
    df.groupby("Tweet_Category")["Engagement_Rate"]
    .mean()
    .sort_values(ascending=False)
)

fig, ax = plt.subplots(constrained_layout=True)
ax.bar(
    cat_engagement.index,
    cat_engagement.values,
    color="orange",
    edgecolor="black",
    linewidth=0.5,
)
ax.set_title("Average Engagement Rate by Category")
ax.set_xlabel("Tweet Category")
ax.set_ylabel("Avg Engagement Rate (%)")
# Rotate category labels for readability.
plt.setp(ax.get_xticklabels(), rotation=45, ha="right")
fig.savefig(chart_path("top_categories_engagement.png"), dpi=150)
plt.close(fig)
print("       -> saved.")

# ===========================================================================
# DONE
# ===========================================================================
print("\n" + "=" * 70)
print("  ALL DONE — EDA script finished successfully.")
print(f"  Charts saved to: {SCREEN_DIR}/")
print("=" * 70)