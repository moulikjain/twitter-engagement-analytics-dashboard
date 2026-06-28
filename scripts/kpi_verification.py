"""
KPI Verification Script for Twitter Engagement Analytics Dashboard
===================================================================
This script loads the Twitter engagement dataset and calculates a set of
Key Performance Indicators (KPIs) to verify data quality and surface
high-level engagement insights.

It is designed to be beginner-friendly — every step is commented so you
can follow the logic from start to finish.
"""

# ---------------------------------------------------------------------------
# IMPORTS
# ---------------------------------------------------------------------------
import pandas as pd
import os

# ---------------------------------------------------------------------------
# CONFIGURATION
# ---------------------------------------------------------------------------
# Path to the raw CSV file
CSV_PATH = "/home/z/my-project/twitter-engagement-analytics-dashboard/data/raw/twitter_engagement_data.csv"

# Path where the formatted KPI summary will be saved
OUTPUT_PATH = "/home/z/my-project/twitter-engagement-analytics-dashboard/data/processed/kpi_summary.txt"

# ---------------------------------------------------------------------------
# HELPER FUNCTIONS
# ---------------------------------------------------------------------------

def divider(char="=", width=72):
    """Return a horizontal divider line for pretty-printing."""
    return char * width


def section_header(title, width=72):
    """Return a centered section header wrapped in divider lines."""
    return f"\n{divider()}\n  {title}\n{divider()}\n"


def fmt_num(value):
    """Format a number with thousands separators (e.g. 1,234,567)."""
    return f"{value:,}"


# ---------------------------------------------------------------------------
# 1. LOAD THE DATASET
# ---------------------------------------------------------------------------
print(section_header("LOADING DATA"))
df = pd.read_csv(CSV_PATH)
print(f"  Rows loaded   : {len(df):,}")
print(f"  Columns loaded: {len(df.columns)}")
print(f"  Column names  : {', '.join(df.columns.tolist())}")

# ---------------------------------------------------------------------------
# BUILD THE REPORT (both console output and file output share the same lines)
# ---------------------------------------------------------------------------
# We'll accumulate every line into a list so we can print to the terminal
# AND write to a text file in one pass.
report_lines = []

def log(text=""):
    """Append a line to the report and also print it to the console."""
    report_lines.append(text)
    print(text)


# ===================================================================
# KPI 1 — Total Tweets
# ===================================================================
log(section_header("KPI 1: TOTAL TWEETS"))
total_tweets = len(df)
log(f"  Total Tweets: {fmt_num(total_tweets)}")
log(f"  Expected    : 5,000")
log(f"  Match       : {'YES' if total_tweets == 5000 else 'NO — CHECK DATA!'}")

# ===================================================================
# KPI 2 — Total Impressions
# ===================================================================
log(section_header("KPI 2: TOTAL IMPRESSIONS"))
total_impressions = df["Impressions"].sum()
log(f"  Total Impressions: {fmt_num(int(total_impressions))}")

# ===================================================================
# KPI 3 — Total Engagements
# ===================================================================
log(section_header("KPI 3: TOTAL ENGAGEMENTS"))
total_engagements = df["Engagements"].sum()
log(f"  Total Engagements: {fmt_num(int(total_engagements))}")

# ===================================================================
# KPI 4 — Average Engagement Rate (from the column)
# ===================================================================
log(section_header("KPI 4: AVERAGE ENGAGEMENT RATE (from column)"))
avg_engagement_rate_col = df["Engagement_Rate"].mean()
log(f"  Mean Engagement_Rate: {avg_engagement_rate_col:.2f}%")

# ===================================================================
# KPI 5 — Engagement Rate calculated from totals (vs column mean)
# ===================================================================
log(section_header("KPI 5: ENGAGEMENT RATE — TOTALS VS COLUMN MEAN"))
# Calculate engagement rate as: (Total Engagements / Total Impressions) * 100
calculated_engagement_rate = (total_engagements / total_impressions) * 100
log(f"  Calculated (Total Engagements / Total Impressions * 100): {calculated_engagement_rate:.2f}%")
log(f"  Column Mean (KPI 4)                                : {avg_engagement_rate_col:.2f}%")
log(f"  Difference                                         : {abs(calculated_engagement_rate - avg_engagement_rate_col):.2f}%")
log(f"  NOTE: These differ because the column mean is the average of")
log(f"        per-tweet rates, while the totals-based rate is the")
log(f"        aggregate rate weighted by impressions.")

# ===================================================================
# KPI 6 — Median Engagement Rate
# ===================================================================
log(section_header("KPI 6: MEDIAN ENGAGEMENT RATE"))
median_engagement_rate = df["Engagement_Rate"].median()
log(f"  Median Engagement_Rate: {median_engagement_rate:.2f}%")

# ===================================================================
# KPI 7 — Total Likes, Retweets, Replies
# ===================================================================
log(section_header("KPI 7: TOTAL LIKES, RETWEETS, REPLIES"))
total_likes = df["Likes"].sum()
total_retweets = df["Retweets"].sum()
total_replies = df["Replies"].sum()
log(f"  Total Likes   : {fmt_num(int(total_likes))}")
log(f"  Total Retweets: {fmt_num(int(total_retweets))}")
log(f"  Total Replies : {fmt_num(int(total_replies))}")

# ===================================================================
# KPI 8 — Likes + Retweets as % of Total Engagements
# ===================================================================
log(section_header("KPI 8: LIKES + RETWEETS AS % OF TOTAL ENGAGEMENTS"))
likes_plus_retweets = total_likes + total_retweets
pct_likes_retweets = (likes_plus_retweets / total_engagements) * 100
log(f"  Likes + Retweets        : {fmt_num(int(likes_plus_retweets))}")
log(f"  Total Engagements       : {fmt_num(int(total_engagements))}")
log(f"  Percentage              : {pct_likes_retweets:.2f}%")

# ===================================================================
# KPI 9 — Media Performance (with media vs. without media)
# ===================================================================
log(section_header("KPI 9: MEDIA PERFORMANCE"))
# Filter tweets that have media (Has_Media is True) vs. those that don't
with_media = df[df["Has_Media"] == True]
without_media = df[df["Has_Media"] == False]
avg_er_with_media = with_media["Engagement_Rate"].mean()
avg_er_without_media = without_media["Engagement_Rate"].mean()
log(f"  Tweets with media    : {len(with_media):,}  |  Avg Engagement Rate: {avg_er_with_media:.2f}%")
log(f"  Tweets without media : {len(without_media):,}  |  Avg Engagement Rate: {avg_er_without_media:.2f}%")
diff_media = avg_er_with_media - avg_er_without_media
log(f"  Difference            : {diff_media:+.2f}% ({'media tweets perform better' if diff_media > 0 else 'non-media tweets perform better'})")

# ===================================================================
# KPI 10 — Hashtag Performance (with hashtag vs. without)
# ===================================================================
log(section_header("KPI 10: HASHTAG PERFORMANCE"))
with_hashtag = df[df["Has_Hashtag"] == True]
without_hashtag = df[df["Has_Hashtag"] == False]
avg_er_with_hashtag = with_hashtag["Engagement_Rate"].mean()
avg_er_without_hashtag = without_hashtag["Engagement_Rate"].mean()
log(f"  Tweets with hashtag    : {len(with_hashtag):,}  |  Avg Engagement Rate: {avg_er_with_hashtag:.2f}%")
log(f"  Tweets without hashtag : {len(without_hashtag):,}  |  Avg Engagement Rate: {avg_er_without_hashtag:.2f}%")
diff_hashtag = avg_er_with_hashtag - avg_er_without_hashtag
log(f"  Difference              : {diff_hashtag:+.2f}% ({'hashtag tweets perform better' if diff_hashtag > 0 else 'non-hashtag tweets perform better'})")

# ===================================================================
# KPI 11 — App Open Impact (App_Opens > 0 vs. App_Opens = 0)
# ===================================================================
log(section_header("KPI 11: APP OPEN IMPACT"))
with_app_opens = df[df["App_Opens"] > 0]
without_app_opens = df[df["App_Opens"] == 0]
avg_er_with_app = with_app_opens["Engagement_Rate"].mean()
avg_er_without_app = without_app_opens["Engagement_Rate"].mean()
log(f"  Tweets with App_Opens > 0 : {len(with_app_opens):,}  |  Avg Engagement Rate: {avg_er_with_app:.2f}%")
log(f"  Tweets with App_Opens = 0 : {len(without_app_opens):,}  |  Avg Engagement Rate: {avg_er_without_app:.2f}%")
diff_app = avg_er_with_app - avg_er_without_app
log(f"  Difference                 : {diff_app:+.2f}% ({'app-open tweets perform better' if diff_app > 0 else 'non-app-open tweets perform better'})")

# ===================================================================
# KPI 12 — Top 5 Tweets by (Likes + Retweets)
# ===================================================================
log(section_header("KPI 12: TOP 5 TWEETS BY (LIKES + RETWEETS)"))

# Create a temporary column that sums Likes and Retweets for ranking
df["_likes_retweets_sum"] = df["Likes"] + df["Retweets"]

# Sort descending and pick the top 5
top5 = df.nlargest(5, "_likes_retweets_sum")

# Pretty-print each tweet
for rank, (_, row) in enumerate(top5.iterrows(), start=1):
    log(f"  #{rank}")
    log(f"    Tweet ID       : {row['Tweet_ID']}")
    log(f"    User Profile   : {row['User_Profile']}")
    log(f"    Likes          : {fmt_num(int(row['Likes']))}")
    log(f"    Retweets       : {fmt_num(int(row['Retweets']))}")
    log(f"    Likes+Retweets : {fmt_num(int(row['_likes_retweets_sum']))}")
    log(f"    Engagement Rate: {row['Engagement_Rate']:.2f}%")
    log("")

# Clean up the temporary column
df.drop(columns=["_likes_retweets_sum"], inplace=True)

# ===================================================================
# FINAL SUMMARY
# ===================================================================
log(section_header("VERIFICATION COMPLETE"))
log(f"  All {total_tweets:,} tweets processed successfully.")
log(f"  KPI summary saved to: {OUTPUT_PATH}")

# ---------------------------------------------------------------------------
# SAVE THE REPORT TO A TEXT FILE
# ---------------------------------------------------------------------------
# Ensure the output directory exists before writing
os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)

with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
    f.write("\n".join(report_lines))

print(f"\n  [OK] KPI summary written to {OUTPUT_PATH}")