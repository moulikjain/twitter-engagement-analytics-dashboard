# Power BI Dashboard Design Specification

This document provides the complete design specification for the Twitter Engagement Analytics Power BI dashboard, covering layout, visuals, filters, and formatting for each of the four dashboard pages.

---

## Global Dashboard Settings

### Theme & Formatting
- **Theme**: Custom professional theme with a clean, modern aesthetic
- **Background Color**: White (#FFFFFF) for all pages
- **Font Family**: Segoe UI (default Power BI font)
- **Title Font Size**: 18 pt bold for page titles, 14 pt bold for section headers
- **KPI Card Font Size**: 28 pt bold for values, 12 pt for labels
- **Color Palette**:
  - Primary Blue: #118DFF (main brand color)
  - Success Green: #0B8043 (positive indicators)
  - Warning Orange: #DD6D12 (caution indicators)
  - Neutral Gray: #B3B3B3 (secondary elements)
  - Dark Text: #333333 (all text)
  - Light Gray: #F3F3F3 (card backgrounds)
- **Grid Lines**: Light gray, horizontal only
- **Legend Position**: Bottom center for all charts

### Page Navigation
- Page tabs at the bottom of the dashboard
- Tab labels: "Executive Overview", "Engagement & Content", "Interactions & Behavior", "Insights & Recommendations"
- Consistent page title in the top-left corner of each page

### Slicer Panel (Applied Globally)
- A single slicer for **Tweet Category** placed at the top of each page
- Dropdown style, single-select
- Allows users to filter the entire dashboard to a specific content category

---

## Page 1 — Executive Overview

**Owner**: Shared

### Layout: 2×3 Grid

```
+-------------------+-------------------+-------------------+
|                   |                   |                   |
|   KPI Card:       |   KPI Card:       |   KPI Card:       |
|   Total Tweets    |   Total Impressions|  Total Engagements|
|                   |                   |                   |
+-------------------+-------------------+-------------------+
|                   |                   |                   |
|   KPI Card:       |   Monthly         |   Engagement      |
|   Avg Engagement  |   Overview        |   Rate            |
|   Rate            |   (Line Chart)    |   Distribution    |
|                   |                   |   (Histogram)     |
+-------------------+-------------------+-------------------+
|                                       |                   |
|   Tweet Category Distribution         |   Performance     |
|   (Donut Chart)                       |   Summary Table   |
|                                       |                   |
+---------------------------------------+-------------------+
```

### Visual Specifications

**KPI Card 1: Total Tweets**
- Measure: `Total Tweets = COUNTROWS('twitter_engagement_data')`
- Display: Large number, no decimal places
- Label: "Total Tweets"
- Icon: Chat bubble or tweet icon
- Background: Light gray card (#F3F3F3)

**KPI Card 2: Total Impressions**
- Measure: `Total Impressions = SUM('twitter_engagement_data'[Impressions])`
- Display: Large number with comma separators
- Label: "Total Impressions"
- Icon: Eye icon
- Background: Light gray card

**KPI Card 3: Total Engagements**
- Measure: `Total Engagements = SUM('twitter_engagement_data'[Engagements])`
- Display: Large number with comma separators
- Label: "Total Engagements"
- Icon: Thumbs up / interaction icon
- Background: Light gray card

**KPI Card 4: Average Engagement Rate**
- Measure: `Average Engagement Rate = AVERAGE('twitter_engagement_data'[Engagement_Rate])`
- Display: Number with 2 decimal places + "%" suffix
- Label: "Avg Engagement Rate"
- Indicator: Up arrow if > 5%, neutral otherwise
- Background: Light gray card

**Monthly Overview (Line Chart)**
- Type: Line chart with markers
- X-Axis: Tweet_Date (hierarchy: Month)
- Y-Axis: Total Engagements
- Additional Line: Total Impressions (secondary axis, right side)
- Title: "Monthly Performance Overview"
- Color: Blue for Engagements, Gray for Impressions

**Engagement Rate Distribution (Column/Histogram Chart)**
- Type: Column chart (binned)
- X-Axis: Engagement_Rate (binned ranges: 0-1%, 1-2%, 2-3%, ..., 14-15%)
- Y-Axis: Count of Tweets
- Title: "Engagement Rate Distribution"
- Color: Blue gradient
- Data Labels: On (top of each bar)

**Tweet Category Distribution (Donut Chart)**
- Type: Donut chart
- Legend: Tweet_Category
- Values: Count of Tweet_ID
- Title: "Tweets by Category"
- Detail Label: Category name + percentage
- Inner Radius: 50%
- Color: Diverging palette (10 distinct colors)

**Performance Summary Table**
- Type: Table visual
- Columns: Tweet_Category, Total Tweets, Avg Engagement Rate, Total Engagements
- Sort: Total Engagements descending
- Title: "Category Performance Summary"
- Conditional Formatting: Avg Engagement Rate column — green if > 6%, red if < 4%

---

## Page 2 — Engagement & Content Analytics

**Owner**: Analyst A

### Layout: 1×3 Stacked

```
+-----------------------------------------------+
|                                               |
|   Scatter Plot: Media Engagements vs Views    |
|   (with Engagement Rate > 5% highlight)       |
|                                               |
+-----------------------------------------------+
|                                               |
|   Top 10 Tweets Table                         |
|   (Ranked by Likes + Retweets, No Weekends)   |
|                                               |
+-----------------------------------------------+
|                                               |
|   Monthly Engagement Trend                    |
|   (Media vs. Non-Media Lines)                 |
|                                               |
+-----------------------------------------------+
```

### Visual Specifications

**Visual 1: Scatter Plot — Media Performance Analysis**
- Type: Scatter chart
- X-Axis: Media_Views (Sum)
- Y-Axis: Media_Engagements (Sum)
- Size: Engagements (Sum) — bubble size
- Color: High Engagement Rate (calculated column)
  - "High (>5%)" = Blue (#118DFF)
  - "Normal" = Light Gray (#B3B3B3)
- **Filter**: Replies > 10 (applied to this visual only)
- Title: "Media Visibility vs. Media Engagement (Replies > 10)"
- Subtitle: "Blue dots = Engagement Rate > 5%"
- Legend Position: Bottom right

**Visual 2: Top 10 Tweets Analysis (Table)**
- Type: Table visual
- Columns: Rank (calculated index), Tweet_Text (truncated to 80 chars), User_Profile, Likes, Retweets, Likes + Retweets (Row), Engagement_Rate
- **Filter 1**: Is Weekend = FALSE()
- **Sort**: Likes + Retweets (Row) descending
- **Top N Filter**: Top 10 by Likes + Retweets (Row)
- Title: "Top 10 Tweets by Likes + Retweets (Weekdays Only)"
- Conditional Formatting: Likes + Retweets column — data bars (green gradient)
- Column Width: Tweet_Text (60%), User_Profile (15%), metrics (25%)

**Visual 3: Monthly Engagement Trend (Line Chart)**
- Type: Line chart with markers
- X-Axis: Tweet_Date (hierarchy: Month)
- Y-Axis: Average Engagement Rate
- Legend: Has_Media (True / False)
  - True (With Media) = Blue (#118DFF), solid line
  - False (Without Media) = Orange (#DD6D12), dashed line
- Title: "Monthly Engagement Rate: Media vs. Non-Media Content"
- Y-Axis Format: Percentage, 1 decimal place
- Data Labels: On (end of each line, showing final month value)
- Annotations: Add text box noting the engagement rate gap between the two lines

---

## Page 3 — Interaction & User Behavior Analytics

**Owner**: Analyst B

### Layout: 1×3 Stacked

```
+-----------------------------------------------+
|                                               |
|   Clustered Bar Chart:                        |
|   Click Types by Tweet Category               |
|   (Interaction-active tweets only)            |
|                                               |
+-----------------------------------------------+
|                                               |
|   Clustered Bar Chart:                        |
|   Interaction Comparison (Jun-Aug 2020)       |
|   (High Media Engagement only)                |
|                                               |
+-----------------------------------------------+
|                                               |
|   Bar Chart / Card Pair:                      |
|   App Open Impact Analysis                    |
|   (Weekday, 9 AM - 5 PM only)                 |
|                                               |
+-----------------------------------------------+
```

### Visual Specifications

**Visual 1: Clustered Bar Chart — Click Analysis by Category**
- Type: Clustered column chart
- X-Axis: Tweet_Category
- Y-Axis: Sum of click metrics
- Legend Series: Three measures stacked as separate series
  - Total URL Clicks = Blue (#118DFF)
  - Total Profile Clicks = Green (#0B8043)
  - Total Hashtag Clicks = Orange (#DD6D12)
- **Filter**: Has Interaction Activity = TRUE()
- Title: "Click Behavior by Content Category (Interaction-Active Tweets)"
- X-Axis Label: Rotated 45 degrees for readability
- Data Labels: On (top of each bar)

**Visual 2: Clustered Bar Chart — Interaction Comparison**
- Type: Clustered column chart
- X-Axis: Tweet_Category
- Y-Axis: Sum of interaction metrics
- Legend Series:
  - Total Likes = Blue
  - Total Retweets = Green
  - Total Replies = Orange
- **Filter 1**: Media_Engagements > MEDIAN(Media_Engagements)
  - Implementation: Use a measure-based filter or a calculated column
- **Filter 2**: Tweet_Date >= DATE(2020, 6, 1) AND Tweet_Date <= DATE(2020, 8, 31)
- Title: "Interaction Comparison — High Media Engagement Tweets (Jun–Aug 2020)"
- Subtitle: "Filtered to tweets with Media Engagements above median"

**Visual 3: App Open Impact Analysis**
- Type: Two KPI cards side by side (or a simple bar chart with two bars)
- **Layout Option A (KPI Cards)**:
  - Left Card: "Avg ER — With App Opens" using measure `Avg ER - With App Opens`
  - Right Card: "Avg ER — Without App Opens" using measure `Avg ER - Without App Opens`
  - Add a calculated indicator showing the difference
- **Layout Option B (Bar Chart)**:
  - X-Axis: Has App Opens (Yes / No)
  - Y-Axis: Average Engagement Rate
  - Color: Blue for "Yes", Gray for "No"
- **Filters**:
  - Is Weekday = TRUE()
  - Is Business Hours = TRUE()
- Title: "App Open Impact on Engagement Rate (Weekday Business Hours)"
- Subtitle: "Comparing tweets with and without app open events"

---

## Page 4 — Insights & Recommendations

**Owner**: Shared

### Layout: Text-Heavy with KPI Cards

```
+-------------------+-------------------+-------------------+-------------------+
|                   |                   |                   |                   |
|   Total Tweets    |   Total           |   Total           |   Avg Engagement  |
|                   |   Impressions     |   Engagements     |   Rate            |
+-------------------+-------------------+-------------------+-------------------+
|                                       |                                       |
|   Key Findings                        |   Business Insights                  |
|   (Text Box / Card)                   |   (Text Box / Card)                  |
|                                       |                                       |
+---------------------------------------+---------------------------------------+
|                                       |                                       |
|   Recommendations                      |   Strategic Suggestions              |
|   (Text Box / Card)                   |   (Text Box / Card)                  |
|                                       |                                       |
+---------------------------------------+---------------------------------------+
```

### Content Specifications

**Key Findings Section** (Text Box)
Content to include:
- Media tweets achieve ~43% higher engagement rate than non-media tweets (7.05% vs 4.94%)
- Technology and Entertainment are the top-performing content categories by volume
- Hashtag usage provides a measurable engagement lift of ~17%
- Likes and retweets account for ~86% of all engagements
- The engagement rate distribution is right-skewed, with a median of 5.21%
- App open events show a positive correlation with engagement rates

**Business Insights Section** (Text Box)
Content to include:
- Visual content is the single most impactful content feature for driving engagement
- Hashtags serve as an effective discoverability tool, not just a stylistic choice
- The concentration of engagement in likes/retweets suggests audiences prefer passive amplification over active discussion
- Content category selection has a meaningful impact on engagement outcomes
- The right-skewed distribution indicates that a small number of high-performing tweets disproportionately contribute to overall metrics

**Recommendations Section** (Text Box)
Content to include:
- Increase media attachment usage — every tweet should include an image, video, or GIF when possible
- Maintain consistent hashtag usage to maximize content discoverability
- Prioritize Technology and Entertainment content for highest engagement potential
- Focus on creating "viral-worthy" content that can pull the average up, even if most tweets perform moderately
- Use the App Open Impact data to optimize notification and timing strategies

**Strategic Suggestions Section** (Text Box)
Content to include:
- A/B test different media formats (images vs. videos vs. infographics) to optimize the media strategy
- Develop a content calendar that aligns with high-performing categories
- Investigate the link engagement trade-off — consider whether driving off-platform traffic is worth the slight engagement reduction
- Explore whether combining media + hashtags + optimal timing creates a multiplicative engagement effect
- Set engagement rate targets based on category-specific benchmarks rather than a single global target