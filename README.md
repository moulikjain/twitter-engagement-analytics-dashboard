# Twitter Engagement Analytics Dashboard

> A comprehensive Power BI analytics project that analyzes tweet performance, engagement trends, content effectiveness, and user interactions using a synthetic Twitter dataset of 5,000 tweets.

---

## Business Objective

Build a centralized analytics dashboard that enables marketing teams and business stakeholders to answer critical questions about Twitter content performance:

- Which tweets perform best and why?
- Does media content improve engagement?
- Which content categories drive the most user interactions?
- How do engagement trends change over time?
- Do app opens correlate with higher engagement?
- What content strategies should we recommend?

## Dataset Description

| Attribute | Detail |
|---|---|
| Records | 5,000 tweets |
| Time Period | January 2020 – December 2020 |
| Columns | 24 (identifiers, content, features, engagement, clicks, text metrics) |
| User Profiles | 40 unique contributors |
| Content Categories | 10 (Technology, Business, Entertainment, Sports, Health, Politics, Science, Education, Lifestyle, Travel) |

### Key Dataset Statistics
- **Total Impressions**: 19,254,702
- **Total Engagements**: 1,170,037
- **Average Engagement Rate**: 6.15% (Median: 5.21%)
- **Media Tweets**: 57.2% of total
- **Hashtag Tweets**: 64.0% of total

## Technology Stack

| Component | Technology |
|---|---|
| Dashboard | Power BI Desktop |
| Data Processing | Python 3.8+ |
| Data Manipulation | pandas, numpy |
| Visualization (Python) | matplotlib, seaborn |
| Data Format | CSV |
| Documentation | Markdown |
| Version Control | Git / GitHub |

## Dashboard Pages

### Page 1 — Executive Overview
High-level KPI cards (Total Tweets, Total Impressions, Total Engagements, Avg Engagement Rate) with monthly performance overview, engagement rate distribution, and category distribution visuals.

### Page 2 — Engagement & Content Analytics
Scatter plot analyzing media performance, Top 10 tweets table (weekdays only, ranked by Likes + Retweets), and monthly engagement trend comparing media vs. non-media content.

### Page 3 — Interaction & User Behavior Analytics
Click behavior analysis by category, interaction comparison for high-performing content (Jun–Aug 2020), and app open impact analysis (weekday business hours).

### Page 4 — Insights & Recommendations
Synthesized key findings, business insights, actionable recommendations, and strategic content suggestions.

## Key KPIs

| KPI | Value |
|---|---|
| Total Tweets | 5,000 |
| Total Impressions | 19,254,702 |
| Total Engagements | 1,170,037 |
| Average Engagement Rate | 6.15% |
| Median Engagement Rate | 5.21% |
| Media Engagement Lift | +43% (7.05% vs 4.94%) |
| Hashtag Engagement Lift | +17% (6.49% vs 5.54%) |
| Likes + Retweets Share | 85.87% of total engagements |

## Key Insights

1. **Media content drives significantly higher engagement** — tweets with media attachments achieve a 43% higher engagement rate compared to text-only tweets (7.05% vs 4.94%)
2. **Hashtags boost discoverability and engagement** — tweets with hashtags show a 17% engagement rate lift (6.49% vs 5.54%)
3. **Technology leads in both volume and performance** — as the largest category (18.7% of tweets), Technology content consistently performs well
4. **Engagement is dominated by passive actions** — likes and retweets account for 85.87% of all engagements, with replies representing only 14.13%
5. **Distribution is right-skewed** — the mean engagement rate (6.15%) exceeds the median (5.21%), indicating a small number of viral tweets elevate the average
6. **App opens correlate with higher engagement** — tweets that generate app opens show a modest but consistent engagement rate uplift

## Repository Structure

```
twitter-engagement-analytics-dashboard/
├── data/
│   ├── raw/
│   │   └── twitter_engagement_data.csv          # Source dataset (5,000 records)
│   └── processed/
│       ├── twitter_engagement_data.csv          # Processed copy
│       ├── validation_report.txt                # Data quality validation results
│       └── kpi_summary.txt                      # KPI verification summary
├── scripts/
│   ├── data_generation.py                       # Synthetic dataset generator
│   ├── data_validation.py                       # Data quality validation script
│   ├── exploratory_analysis.py                  # EDA with visualizations
│   └── kpi_verification.py                      # KPI calculation & verification
├── notebooks/
│   └── (Convert scripts to .ipynb as needed)
├── powerbi/
│   └── (Twitter_Engagement_Analytics.pbix)
├── screenshots/
│   ├── engagement_rate_distribution.png
│   ├── category_distribution.png
│   ├── monthly_engagement_trend.png
│   ├── media_vs_engagement.png
│   ├── impressions_vs_engagements.png
│   └── top_categories_engagement.png
├── docs/
│   ├── project_specification.md                 # Full project specification
│   ├── data_dictionary.md                       # Column definitions
│   ├── dax_measures.md                          # Power BI DAX measure definitions
│   ├── dashboard_design.md                      # Dashboard layout specification
│   ├── project_report.md                        # Final project report
│   └── collaboration_matrix.md                  # Analyst A/B responsibility matrix
├── requirements.txt                             # Python dependencies
└── README.md                                    # This file
```

## Setup Instructions

### Prerequisites
- Python 3.8 or higher
- Power BI Desktop (for dashboard development)
- Git (for version control)

### 1. Clone the Repository
```bash
git clone https://github.com/your-username/twitter-engagement-analytics-dashboard.git
cd twitter-engagement-analytics-dashboard
```

### 2. Install Python Dependencies
```bash
pip install -r requirements.txt
```

### 3. Run Data Generation (if regenerating the dataset)
```bash
python scripts/data_generation.py
```
Output: `data/raw/twitter_engagement_data.csv`

### 4. Run Data Validation
```bash
python scripts/data_validation.py
```
Output: Console report + `data/processed/validation_report.txt`

### 5. Run Exploratory Analysis
```bash
python scripts/exploratory_analysis.py
```
Output: Console statistics + 6 PNG charts in `screenshots/`

### 6. Run KPI Verification
```bash
python scripts/kpi_verification.py
```
Output: Console report + `data/processed/kpi_summary.txt`

### 7. Build the Power BI Dashboard
1. Open Power BI Desktop
2. Click **Get Data** → **Text/CSV**
3. Select `data/raw/twitter_engagement_data.csv`
4. Apply the DAX measures from `docs/dax_measures.md`
5. Create calculated columns: High Engagement Rate, Is Weekend, Is Weekday, Is Business Hours, Has Interaction Activity
6. Build visuals according to `docs/dashboard_design.md`
7. Save as `powerbi/Twitter_Engagement_Analytics.pbix`

### 8. Convert Scripts to Jupyter Notebooks (Optional)
```bash
pip install jupyter
jupyter nbconvert --to notebook scripts/data_generation.py --output data_generation.ipynb --output-dir notebooks/
jupyter nbconvert --to notebook scripts/exploratory_analysis.py --output exploratory_analysis.ipynb --output-dir notebooks/
```

## Screenshots

### Engagement Rate Distribution
![Engagement Rate Distribution](screenshots/engagement_rate_distribution.png)

### Tweet Category Distribution
![Category Distribution](screenshots/category_distribution.png)

### Monthly Engagement Trend
![Monthly Trend](screenshots/monthly_engagement_trend.png)

### Media vs Non-Media Engagement
![Media Comparison](screenshots/media_vs_engagement.png)

### Impressions vs Engagements
![Impressions vs Engagements](screenshots/impressions_vs_engagements.png)

### Top Categories by Engagement Rate
![Top Categories](screenshots/top_categories_engagement.png)

## Documentation

| Document | Description |
|---|---|
| [Project Specification](docs/project_specification.md) | Objective, scope, stakeholders, KPIs, assumptions, limitations |
| [Data Dictionary](docs/data_dictionary.md) | Complete definitions for all 24 dataset columns |
| [DAX Measures](docs/dax_measures.md) | 28 DAX measure definitions with explanations |
| [Dashboard Design](docs/dashboard_design.md) | Detailed visual specifications for all 4 dashboard pages |
| [Project Report](docs/project_report.md) | Comprehensive findings, analysis, and recommendations |
| [Collaboration Matrix](docs/collaboration_matrix.md) | Analyst A/B responsibility split for presentations |

## License

This project is created for educational and portfolio purposes.

## Contact

Built as a Data Analytics internship capstone project.