# DAX Measures — Twitter Engagement Analytics Dashboard

This document defines all DAX measures required for the Power BI dashboard. Each measure includes the DAX formula, a plain-language explanation, the dashboard page(s) where it is used, and any applicable notes on behavior or filtering.

---

## Core KPI Measures

### 1. Total Tweets
```dax
Total Tweets = COUNTROWS('twitter_engagement_data')
```
**Explanation**: Counts the total number of tweet records in the dataset. Used as the primary volume KPI on the Executive Overview page. Returns 5,000 for the full dataset and adjusts dynamically when filters are applied.

**Used On**: Page 1 — Executive Overview (KPI Card)

---

### 2. Total Impressions
```dax
Total Impressions = SUM('twitter_engagement_data'[Impressions])
```
**Explanation**: Sums the Impressions column across all visible records. Represents the total number of times tweets were displayed to users. Formatted with thousands separators (e.g., 19,254,702).

**Used On**: Page 1 — Executive Overview (KPI Card)

---

### 3. Total Engagements
```dax
Total Engagements = SUM('twitter_engagement_data'[Engagements])
```
**Explanation**: Sums the Engagements column (Likes + Retweets + Replies) across all visible records. Represents the total audience interaction volume.

**Used On**: Page 1 — Executive Overview (KPI Card), Page 4 — Insights & Recommendations (Summary KPIs)

---

### 4. Average Engagement Rate
```dax
Average Engagement Rate =
    AVERAGE('twitter_engagement_data'[Engagement_Rate])
```
**Explanation**: Calculates the mean of the Engagement_Rate column. This represents the average percentage of impressions that converted to engagements across all tweets. Note that this is an unweighted average (each tweet contributes equally), which may differ slightly from a weighted calculation (Total Engagements / Total Impressions × 100).

**Used On**: Page 1 — Executive Overview (KPI Card), Page 2 — Monthly Engagement Trend, Page 3 — App Open Impact Analysis

---

### 5. Calculated Engagement Rate (Weighted)
```dax
Calculated Engagement Rate =
    DIVIDE(
        SUM('twitter_engagement_data'[Engagements]),
        SUM('twitter_engagement_data'[Impressions]),
        0
    ) * 100
```
**Explanation**: Calculates engagement rate from the totals, providing an impression-weighted average. This value accounts for the fact that tweets with more impressions contribute more to the overall rate. The DIVIDE function handles division by zero gracefully.

**Used On**: KPI verification, Page 4 — Insights & Recommendations

---

## Engagement Breakdown Measures

### 6. Total Likes
```dax
Total Likes = SUM('twitter_engagement_data'[Likes])
```
**Explanation**: Sums all like actions across visible records. Likes represent the most common engagement type and typically account for 55-65% of total engagements.

**Used On**: Page 3 — Interaction Comparison Analysis, Page 4 — Summary KPIs

---

### 7. Total Retweets
```dax
Total Retweets = SUM('twitter_engagement_data'[Retweets])
```
**Explanation**: Sums all retweet actions across visible records. Retweets indicate content amplification and typically account for 20-30% of total engagements.

**Used On**: Page 3 — Interaction Comparison Analysis, Page 4 — Summary KPIs

---

### 8. Total Replies
```dax
Total Replies = SUM('twitter_engagement_data'[Replies])
```
**Explanation**: Sums all reply actions across visible records. Replies represent conversational engagement and typically account for 10-20% of total engagements.

**Used On**: Page 3 — Interaction Comparison Analysis, Page 4 — Summary KPIs

---

### 9. Likes Plus Retweets
```dax
Likes + Retweets =
    SUM('twitter_engagement_data'[Likes]) + SUM('twitter_engagement_data'[Retweets])
```
**Explanation**: Combines likes and retweets into a single metric. This is used to rank the Top 10 Tweets on Page 2, as likes and retweets together represent the dominant engagement actions (~85% of total). Used as the sorting metric for the top performers table.

**Used On**: Page 2 — Top 10 Tweets Analysis (Ranking Metric)

---

### 10. Likes + Retweets (Row Level)
```dax
Likes + Retweets (Row) =
    'twitter_engagement_data'[Likes] + 'twitter_engagement_data'[Retweets]
```
**Explanation**: A calculated column (or row-level measure) that computes the sum of likes and retweets for each individual tweet. Used as the sort expression in the Top 10 table visual, which requires a per-row value for ranking.

**Used On**: Page 2 — Top 10 Tweets Analysis (Per-tweet ranking)

---

## Media Performance Measures

### 11. Total Media Views
```dax
Total Media Views = SUM('twitter_engagement_data'[Media_Views])
```
**Explanation**: Sums media view counts across all records. Only tweets with Has_Media = True will have non-zero values. Used in the scatter plot to understand media visibility scale.

**Used On**: Page 2 — Scatter Plot (X-Axis)

---

### 12. Total Media Engagements
```dax
Total Media Engagements = SUM('twitter_engagement_data'[Media_Engagements])
```
**Explanation**: Sums media-specific engagement counts. Only tweets with Has_Media = True will have non-zero values. Used in the scatter plot to understand media interaction levels.

**Used On**: Page 2 — Scatter Plot (Y-Axis), Page 3 — Interaction Comparison (Filter Condition)

---

### 13. Median Media Engagement
```dax
Median Media Engagement =
    MEDIAN('twitter_engagement_data'[Media_Engagements])
```
**Explanation**: Calculates the median value of Media_Engagements across all records (including zeros for non-media tweets). Used as the threshold filter in the Interaction Comparison Analysis visual — only tweets with Media_Engagements above this median value are included.

**Used On**: Page 3 — Interaction Comparison Analysis (Filter: Media Engagement > Median)

---

## Interaction & Click Measures

### 14. Total URL Clicks
```dax
Total URL Clicks = SUM('twitter_engagement_data'[URL_Clicks])
```
**Explanation**: Sums all URL click actions. Only tweets with Has_Link = True will have non-zero values. Measures off-platform traffic generation effectiveness.

**Used On**: Page 3 — Clustered Bar Chart (URL Clicks series)

---

### 15. Total Profile Clicks
```dax
Total Profile Clicks = SUM('twitter_engagement_data'[Profile_Clicks])
```
**Explanation**: Sums all profile click actions. Measures how effectively tweets drive interest in the tweet author.

**Used On**: Page 3 — Clustered Bar Chart (Profile Clicks series)

---

### 16. Total Hashtag Clicks
```dax
Total Hashtag Clicks = SUM('twitter_engagement_data'[Hashtag_Clicks])
```
**Explanation**: Sums all hashtag click actions. Only tweets with Has_Hashtag = True will have non-zero values. Measures topic exploration behavior.

**Used On**: Page 3 — Clustered Bar Chart (Hashtag Clicks series)

---

### 17. Total App Opens
```dax
Total App Opens = SUM('twitter_engagement_data'[App_Opens])
```
**Explanation**: Sums all app open events triggered by tweets. Measures the tweet's ability to drive users back to the Twitter platform.

**Used On**: Page 3 — App Open Impact Analysis

---

## Conditional & Segment Measures

### 18. Avg Engagement Rate - With Media
```dax
Avg ER - With Media =
    CALCULATE(
        AVERAGE('twitter_engagement_data'[Engagement_Rate]),
        'twitter_engagement_data'[Has_Media] = TRUE()
    )
```
**Explanation**: Calculates the average engagement rate for tweets that include media attachments. Uses CALCULATE to apply the media filter context. Compared against the non-media measure to quantify the media engagement lift.

**Used On**: Page 2 — Monthly Engagement Trend (Media line), Page 4 — Insights

---

### 19. Avg Engagement Rate - Without Media
```dax
Avg ER - Without Media =
    CALCULATE(
        AVERAGE('twitter_engagement_data'[Engagement_Rate]),
        'twitter_engagement_data'[Has_Media] = FALSE()
    )
```
**Explanation**: Calculates the average engagement rate for text-only tweets (no media). Compared against the media measure to quantify the engagement gap.

**Used On**: Page 2 — Monthly Engagement Trend (Non-Media line), Page 4 — Insights

---

### 20. Avg Engagement Rate - With App Opens
```dax
Avg ER - With App Opens =
    CALCULATE(
        AVERAGE('twitter_engagement_data'[Engagement_Rate]),
        'twitter_engagement_data'[App_Opens] > 0
    )
```
**Explanation**: Calculates the average engagement rate for tweets that generated at least one app open event. Used in the App Open Impact Analysis to measure whether app-open behavior correlates with higher engagement.

**Used On**: Page 3 — App Open Impact Analysis (With App Opens segment)

---

### 21. Avg Engagement Rate - Without App Opens
```dax
Avg ER - Without App Opens =
    CALCULATE(
        AVERAGE('twitter_engagement_data'[Engagement_Rate]),
        'twitter_engagement_data'[App_Opens] = 0
    )
```
**Explanation**: Calculates the average engagement rate for tweets that did not generate any app opens. Serves as the baseline for comparison in the App Open Impact Analysis.

**Used On**: Page 3 — App Open Impact Analysis (Without App Opens segment)

---

### 22. High Engagement Rate Flag
```dax
High Engagement Rate =
    IF(
        'twitter_engagement_data'[Engagement_Rate] > 5,
        "High (>5%)",
        "Normal"
    )
```
**Explanation**: A calculated column that categorizes each tweet as "High (>5%)" or "Normal" based on whether its engagement rate exceeds the 5% threshold. Used in the Page 2 scatter plot to apply conditional formatting and highlight high-performing tweets.

**Used On**: Page 2 — Scatter Plot (Highlight Condition)

---

### 23. Weekend Flag
```dax
Is Weekend =
    IF(
        WEEKDAY('twitter_engagement_data'[Tweet_Date], 2) >= 6,
        TRUE(),
        FALSE()
    )
```
**Explanation**: A calculated column that identifies whether a tweet was posted on a weekend (Saturday = 6, Sunday = 7 in WEEKDAY with return_type = 2). Used as a filter in the Top 10 Tweets table to exclude weekend tweets from the ranking.

**Used On**: Page 2 — Top 10 Tweets Analysis (Filter: Exclude Weekends)

---

### 24. Weekday Flag
```dax
Is Weekday =
    IF(
        WEEKDAY('twitter_engagement_data'[Tweet_Date], 2) <= 5,
        TRUE(),
        FALSE()
    )
```
**Explanation**: A calculated column that identifies whether a tweet was posted on a weekday (Monday through Friday). Used as a filter in the App Open Impact Analysis to include only weekday tweets.

**Used On**: Page 3 — App Open Impact Analysis (Filter: Weekday Tweets Only)

---

### 25. Business Hours Flag
```dax
Is Business Hours =
    IF(
        HOUR('twitter_engagement_data'[Tweet_Time]) >= 9 &&
        HOUR('twitter_engagement_data'[Tweet_Time]) <= 17,
        TRUE(),
        FALSE()
    )
```
**Explanation**: A calculated column that identifies whether a tweet was posted during standard business hours (9:00 AM to 5:00 PM inclusive). Combined with the Weekday Flag to isolate tweets posted during typical working hours for the App Open Impact Analysis.

**Used On**: Page 3 — App Open Impact Analysis (Filter: 9 AM – 5 PM)

---

### 26. Has Interaction Activity Flag
```dax
Has Interaction Activity =
    IF(
        'twitter_engagement_data'[URL_Clicks] > 0 ||
        'twitter_engagement_data'[Profile_Clicks] > 0 ||
        'twitter_engagement_data'[Hashtag_Clicks] > 0,
        TRUE(),
        FALSE()
    )
```
**Explanation**: A calculated column that identifies tweets with at least one type of click activity (URL, Profile, or Hashtag). Used as a filter in the Page 3 Clustered Bar Chart to include only tweets that generated interaction activity, ensuring the chart focuses on meaningful user behavior data.

**Used On**: Page 3 — Clustered Bar Chart (Filter: Interaction Activity Only)

---

## Monthly Trend Measures

### 27. Avg Engagement Rate by Month
```dax
Avg ER by Month =
    AVERAGE('twitter_engagement_data'[Engagement_Rate])
```
**Explanation**: When used in a visual grouped by month, this measure calculates the average engagement rate for each month. In the Monthly Engagement Trend chart, it produces two separate lines — one for media tweets and one for non-media tweets — by applying the Has_Media filter context through the legend.

**Used On**: Page 2 — Monthly Engagement Trend (Line Values)

---

## Summary Measure

### 28. Median Engagement Rate
```dax
Median Engagement Rate = MEDIAN('twitter_engagement_data'[Engagement_Rate])
```
**Explanation**: Calculates the middle value of the engagement rate distribution. More robust to outliers than the mean, making it useful for understanding the "typical" tweet performance. A median lower than the mean indicates a right-skewed distribution (common in engagement data where a few viral tweets pull the average up).

**Used On**: Page 1 — Executive Overview, Page 4 — Summary KPIs