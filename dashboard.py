"""
Twitter Engagement Analytics Dashboard — Streamlit Web Application
===================================================================
A complete 4-page interactive dashboard built with Streamlit and Plotly.
Replicates the Power BI dashboard design for Mac/Linux users.

Run: streamlit run dashboard.py
"""

import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
import plotly.graph_objects as go
from plotly.subplots import make_subplots
import os

# ============================================================
# Page Configuration
# ============================================================
st.set_page_config(
    page_title="Twitter Engagement Analytics",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ============================================================
# Custom CSS for Professional Styling
# ============================================================
st.markdown("""
<style>
    /* Main container */
    .main .block-container {
        padding-top: 2rem;
        padding-bottom: 2rem;
        max-width: 1400px;
    }

    /* KPI Card Styling */
    .kpi-card {
        background: linear-gradient(135deg, #f8f9fa 0%, #ffffff 100%);
        border-radius: 12px;
        padding: 1.5rem;
        box-shadow: 0 2px 8px rgba(0,0,0,0.08);
        border-left: 4px solid #118DFF;
        text-align: center;
    }
    .kpi-card.green { border-left-color: #0B8043; }
    .kpi-card.orange { border-left-color: #DD6D12; }
    .kpi-card.purple { border-left-color: #7B2FBE; }

    .kpi-value {
        font-size: 2.2rem;
        font-weight: 700;
        color: #1a1a2e;
        margin-bottom: 0.25rem;
    }
    .kpi-label {
        font-size: 0.9rem;
        color: #666;
        text-transform: uppercase;
        letter-spacing: 0.5px;
        font-weight: 600;
    }

    /* Section Headers */
    .section-header {
        font-size: 1.3rem;
        font-weight: 700;
        color: #1a1a2e;
        margin-top: 1.5rem;
        margin-bottom: 0.75rem;
        padding-bottom: 0.5rem;
        border-bottom: 2px solid #e0e0e0;
    }

    /* Insight Box */
    .insight-box {
        background: #f0f7ff;
        border-left: 4px solid #118DFF;
        padding: 1rem 1.25rem;
        border-radius: 0 8px 8px 0;
        margin-bottom: 1rem;
    }
    .insight-box.green {
        background: #f0faf4;
        border-left-color: #0B8043;
    }
    .insight-box.orange {
        background: #fff8f0;
        border-left-color: #DD6D12;
    }
    .insight-box.purple {
        background: #f8f0ff;
        border-left-color: #7B2FBE;
    }

    /* Sidebar */
    .css-1d391kg { padding-top: 2rem; }
</style>
""", unsafe_allow_html=True)


# ============================================================
# Data Loading with Caching
# ============================================================
@st.cache_data
def load_data():
    """Load and prepare the Twitter engagement dataset."""
    # Try multiple paths
    possible_paths = [
        "data/raw/twitter_engagement_data.csv",
        "twitter-engagement-analytics-dashboard/data/raw/twitter_engagement_data.csv",
    ]
    for path in possible_paths:
        if os.path.exists(path):
            df = pd.read_csv(path)
            break
    else:
        st.error("Dataset not found. Place twitter_engagement_data.csv in data/raw/")
        st.stop()

    # Parse dates and times
    df["Tweet_Date"] = pd.to_datetime(df["Tweet_Date"])
    df["Month"] = df["Tweet_Date"].dt.to_period("M").astype(str)
    df["MonthNum"] = df["Tweet_Date"].dt.month
    df["DayOfWeek"] = df["Tweet_Date"].dt.dayofweek  # 0=Mon, 6=Sun
    df["Is_Weekend"] = df["DayOfWeek"] >= 5
    df["Is_Weekday"] = df["DayOfWeek"] <= 4

    # Parse time for business hours check
    df["Hour"] = pd.to_datetime(df["Tweet_Time"], format="%H:%M:%S").dt.hour
    df["Is_Business_Hours"] = (df["Hour"] >= 9) & (df["Hour"] <= 17)

    # Computed columns
    df["Likes_Retweets"] = df["Likes"] + df["Retweets"]
    df["Has_Interaction"] = (df["URL_Clicks"] > 0) | (df["Profile_Clicks"] > 0) | (df["Hashtag_Clicks"] > 0)
    df["High_ER"] = df["Engagement_Rate"] > 5

    return df


df = load_data()

# ============================================================
# Sidebar — Global Filters
# ============================================================
with st.sidebar:
    st.title("📊 Twitter Analytics")
    st.markdown("---")

    # Category Slicer
    all_categories = sorted(df["Tweet_Category"].unique())
    selected_categories = st.multiselect(
        "Filter by Category",
        options=all_categories,
        default=all_categories,
        help="Select categories to include in the dashboard"
    )

    # Date Range
    st.markdown("**Date Range**")
    min_date = df["Tweet_Date"].min().date()
    max_date = df["Tweet_Date"].max().date()
    date_range = st.date_input(
        "Select range",
        value=(min_date, max_date),
        min_value=min_date,
        max_value=max_date
    )

    st.markdown("---")
    st.caption(f"Dataset: {len(df):,} tweets")
    st.caption("Jan 2020 – Dec 2020")

# Apply filters
mask_category = df["Tweet_Category"].isin(selected_categories)
mask_date = (df["Tweet_Date"].dt.date >= date_range[0]) & (df["Tweet_Date"].dt.date <= date_range[1])
filtered_df = df[mask_category & mask_date].copy()

# ============================================================
# Helper Functions
# ============================================================
def format_number(n):
    """Format large numbers with commas."""
    if n >= 1_000_000:
        return f"{n/1_000_000:.2f}M"
    elif n >= 1_000:
        return f"{n/1_000:.1f}K"
    return f"{n:,.0f}"


def render_kpi_cards(metrics):
    """Render a row of KPI cards."""
    cols = st.columns(len(metrics))
    colors = ["", "green", "orange", "purple"]
    for i, (label, value, color) in enumerate(metrics):
        with cols[i]:
            color_class = colors[i % len(colors)] if not color else color
            st.markdown(f"""
            <div class="kpi-card {color_class}">
                <div class="kpi-value">{value}</div>
                <div class="kpi-label">{label}</div>
            </div>
            """, unsafe_allow_html=True)


def render_insight_box(title, content, color=""):
    """Render a styled insight/recommendation box."""
    st.markdown(f"""
    <div class="insight-box {color}">
        <strong>{title}</strong><br>
        {content}
    </div>
    """, unsafe_allow_html=True)


# ============================================================
# Color Palette
# ============================================================
COLORS = {
    "primary": "#118DFF",
    "green": "#0B8043",
    "orange": "#DD6D12",
    "purple": "#7B2FBE",
    "red": "#D13438",
    "gray": "#B3B3B3",
    "dark": "#333333"
}

CATEGORY_COLORS = px.colors.qualitative.Set3


# ============================================================
# PAGE 1 — EXECUTIVE OVERVIEW
# ============================================================
def page_executive_overview(data):
    st.header("Executive Overview")
    st.caption("High-level KPIs and performance summary")

    # KPI Cards
    total_tweets = len(data)
    total_impressions = data["Impressions"].sum()
    total_engagements = data["Engagements"].sum()
    avg_er = data["Engagement_Rate"].mean()

    render_kpi_cards([
        ("Total Tweets", f"{total_tweets:,}", ""),
        ("Total Impressions", format_number(total_impressions), "green"),
        ("Total Engagements", format_number(total_engagements), "orange"),
        ("Avg Engagement Rate", f"{avg_er:.2f}%", "purple")
    ])

    st.markdown("<br>", unsafe_allow_html=True)

    # Row: Monthly Trend + Engagement Distribution
    col_left, col_right = st.columns([3, 2])

    with col_left:
        st.markdown('<div class="section-header">Monthly Performance Overview</div>', unsafe_allow_html=True)

        monthly = data.groupby("MonthNum").agg(
            Engagements=("Engagements", "sum"),
            Avg_ER=("Engagement_Rate", "mean"),
            Tweets=("Tweet_ID", "count")
        ).reset_index()
        month_labels = ["Jan", "Feb", "Mar", "Apr", "May", "Jun",
                        "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]
        monthly["Month_Label"] = monthly["MonthNum"].apply(lambda x: month_labels[x - 1])

        fig = make_subplots(specs=[[{"secondary_y": True}]])
        fig.add_trace(
            go.Bar(x=monthly["Month_Label"], y=monthly["Engagements"],
                   name="Engagements", marker_color=COLORS["primary"], opacity=0.7),
            secondary_y=False
        )
        fig.add_trace(
            go.Scatter(x=monthly["Month_Label"], y=monthly["Avg_ER"],
                       name="Avg ER (%)", mode="lines+markers",
                       line=dict(color=COLORS["orange"], width=2.5),
                       marker=dict(size=8)),
            secondary_y=True
        )
        fig.update_layout(
            height=350, margin=dict(t=10, b=40),
            legend=dict(orientation="h", yanchor="bottom", y=1.02),
            xaxis_title="Month",
            yaxis_title="Total Engagements",
            yaxis2_title="Avg Engagement Rate (%)"
        )
        fig.update_yaxes(title_text="Avg Engagement Rate (%)", secondary_y=True)
        st.plotly_chart(fig, width="stretch")

    with col_right:
        st.markdown('<div class="section-header">Engagement Rate Distribution</div>', unsafe_allow_html=True)

        fig = px.histogram(
            data, x="Engagement_Rate",
            nbins=30,
            color_discrete_sequence=[COLORS["primary"]],
            opacity=0.85
        )
        fig.add_vline(x=data["Engagement_Rate"].median(), line_dash="dash",
                       line_color=COLORS["red"],
                       annotation_text=f"Median: {data['Engagement_Rate'].median():.1f}%")
        fig.update_layout(height=350, margin=dict(t=10, b=40),
                          xaxis_title="Engagement Rate (%)",
                          yaxis_title="Number of Tweets",
                          showlegend=False)
        st.plotly_chart(fig, width="stretch")

    # Row: Category Distribution + Performance Table
    col_left, col_right = st.columns(2)

    with col_left:
        st.markdown('<div class="section-header">Tweets by Category</div>', unsafe_allow_html=True)

        cat_counts = data["Tweet_Category"].value_counts().reset_index()
        cat_counts.columns = ["Category", "Count"]
        cat_counts = cat_counts.sort_values("Count")

        fig = px.bar(
            cat_counts, x="Count", y="Category",
            orientation="h",
            color_discrete_sequence=[COLORS["primary"]],
            opacity=0.85
        )
        fig.update_layout(height=350, margin=dict(t=10, b=40),
                          xaxis_title="Number of Tweets",
                          yaxis_title="", showlegend=False)
        st.plotly_chart(fig, width="stretch")

    with col_right:
        st.markdown('<div class="section-header">Category Performance Summary</div>', unsafe_allow_html=True)

        cat_perf = data.groupby("Tweet_Category").agg(
            Tweets=("Tweet_ID", "count"),
            Avg_ER=("Engagement_Rate", "mean"),
            Total_Engagements=("Engagements", "sum"),
            Total_Impressions=("Impressions", "sum")
        ).reset_index()
        cat_perf = cat_perf.sort_values("Total_Engagements", ascending=False)
        cat_perf["Avg_ER"] = cat_perf["Avg_ER"].round(2)
        cat_perf["Total_Engagements"] = cat_perf["Total_Engagements"].apply(format_number)
        cat_perf["Total_Impressions"] = cat_perf["Total_Impressions"].apply(format_number)
        cat_perf.columns = ["Category", "Tweets", "Avg ER (%)", "Engagements", "Impressions"]

        st.dataframe(
            cat_perf.reset_index(drop=True),
            width="stretch",
            column_config={"Category": st.column_config.TextColumn(width="large")}
        )


# ============================================================
# PAGE 2 — ENGAGEMENT & CONTENT ANALYTICS
# ============================================================
def page_engagement_content(data):
    st.header("Engagement & Content Analytics")
    st.caption("Media performance, top tweets, and content strategy analysis")

    # --- Scatter Plot: Media Views vs Media Engagements ---
    st.markdown('<div class="section-header">Media Performance Analysis</div>', unsafe_allow_html=True)

    col_info, _ = st.columns([1, 4])
    with col_info:
        st.caption("**Filter**: Replies > 10  \n**Highlight**: Engagement Rate > 5% (blue dots)")

    scatter_data = data[(data["Replies"] > 10) & (data["Media_Views"] > 0)].copy()

    fig = px.scatter(
        scatter_data,
        x="Media_Views",
        y="Media_Engagements",
        size="Engagements",
        color="High_ER",
        color_discrete_map={True: COLORS["primary"], False: COLORS["gray"]},
        opacity=0.7,
        hover_data=["Tweet_Category", "User_Profile", "Engagement_Rate"],
        category_orders={"High_ER": [True, False]}
    )
    fig.update_layout(
        height=450,
        margin=dict(t=10, b=40),
        xaxis_title="Media Views",
        yaxis_title="Media Engagements",
        legend=dict(orientation="h", yanchor="bottom", y=1.02),
        legend_title_text="Engagement Rate > 5%"
    )
    st.plotly_chart(fig, width="stretch")

    st.markdown("<br>", unsafe_allow_html=True)

    # --- Top 10 Tweets ---
    st.markdown('<div class="section-header">Top 10 Tweets by Likes + Retweets (Weekdays Only)</div>', unsafe_allow_html=True)

    weekday_data = data[~data["Is_Weekend"]].copy()
    top10 = weekday_data.nlargest(10, "Likes_Retweets")[
        ["Tweet_Text", "User_Profile", "Likes", "Retweets", "Likes_Retweets", "Engagement_Rate"]
    ].reset_index(drop=True)
    top10.index = top10.index + 1
    top10.index.name = "Rank"

    # Truncate tweet text for display
    top10["Tweet_Text"] = top10["Tweet_Text"].str[:80] + "..."
    top10["Engagement_Rate"] = top10["Engagement_Rate"].round(2).astype(str) + "%"
    top10["Likes"] = top10["Likes"].apply(lambda x: f"{x:,}")
    top10["Retweets"] = top10["Retweets"].apply(lambda x: f"{x:,}")
    top10["Likes_Retweets"] = top10["Likes_Retweets"].apply(lambda x: f"{x:,}")

    st.dataframe(
        top10,
        width="stretch",
        column_config={
            "Tweet_Text": st.column_config.TextColumn("Tweet", width="large"),
            "User_Profile": st.column_config.TextColumn("Author", width="medium"),
        }
    )

    st.markdown("<br>", unsafe_allow_html=True)

    # --- Monthly Engagement Trend: Media vs Non-Media ---
    st.markdown('<div class="section-header">Monthly Engagement Rate: Media vs. Non-Media</div>', unsafe_allow_html=True)

    month_labels = ["Jan", "Feb", "Mar", "Apr", "May", "Jun",
                    "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]

    media_monthly = data[data["Has_Media"] == True].groupby("MonthNum")["Engagement_Rate"].mean().reset_index()
    no_media_monthly = data[data["Has_Media"] == False].groupby("MonthNum")["Engagement_Rate"].mean().reset_index()

    fig = go.Figure()
    fig.add_trace(go.Scatter(
        x=[month_labels[m - 1] for m in media_monthly["MonthNum"]],
        y=media_monthly["Engagement_Rate"].round(2),
        name="With Media",
        mode="lines+markers",
        line=dict(color=COLORS["primary"], width=2.5),
        marker=dict(size=8)
    ))
    fig.add_trace(go.Scatter(
        x=[month_labels[m - 1] for m in no_media_monthly["MonthNum"]],
        y=no_media_monthly["Engagement_Rate"].round(2),
        name="Without Media",
        mode="lines+markers",
        line=dict(color=COLORS["orange"], width=2.5, dash="dash"),
        marker=dict(size=8)
    ))

    media_avg = data[data["Has_Media"] == True]["Engagement_Rate"].mean()
    no_media_avg = data[data["Has_Media"] == False]["Engagement_Rate"].mean()
    lift = ((media_avg - no_media_avg) / no_media_avg * 100)

    fig.update_layout(
        height=400, margin=dict(t=10, b=40),
        xaxis_title="Month",
        yaxis_title="Average Engagement Rate (%)",
        legend=dict(orientation="h", yanchor="bottom", y=1.02),
        annotations=[
            dict(x=0.02, y=0.98, xref="paper", yref="paper",
                 text=f"Media lift: +{lift:.0f}% ({media_avg:.1f}% vs {no_media_avg:.1f}%)",
                 showarrow=False, font=dict(size=12, color=COLORS["dark"]),
                 bgcolor="rgba(255,255,255,0.8)", bordercolor="#e0e0e0", borderwidth=1)
        ]
    )
    st.plotly_chart(fig, width="stretch")


# ============================================================
# PAGE 3 — INTERACTION & USER BEHAVIOR ANALYTICS
# ============================================================
def page_interaction_behavior(data):
    st.header("Interaction & User Behavior Analytics")
    st.caption("Click patterns, interaction comparisons, and app open impact")

    # --- Click Analysis by Category ---
    st.markdown('<div class="section-header">Click Behavior by Content Category</div>', unsafe_allow_html=True)
    st.caption("Filtered to tweets with interaction activity (URL, Profile, or Hashtag clicks > 0)")

    interaction_data = data[data["Has_Interaction"]].copy()
    click_by_cat = interaction_data.groupby("Tweet_Category").agg(
        URL_Clicks=("URL_Clicks", "sum"),
        Profile_Clicks=("Profile_Clicks", "sum"),
        Hashtag_Clicks=("Hashtag_Clicks", "sum")
    ).reset_index()

    fig = go.Figure()
    fig.add_trace(go.Bar(name="URL Clicks", x=click_by_cat["Tweet_Category"],
                         y=click_by_cat["URL_Clicks"],
                         marker_color=COLORS["primary"]))
    fig.add_trace(go.Bar(name="Profile Clicks", x=click_by_cat["Tweet_Category"],
                         y=click_by_cat["Profile_Clicks"],
                         marker_color=COLORS["green"]))
    fig.add_trace(go.Bar(name="Hashtag Clicks", x=click_by_cat["Tweet_Category"],
                         y=click_by_cat["Hashtag_Clicks"],
                         marker_color=COLORS["orange"]))

    fig.update_layout(
        barmode="group", height=450, margin=dict(t=10, b=60),
        xaxis_title="Content Category",
        yaxis_title="Total Clicks",
        legend=dict(orientation="h", yanchor="bottom", y=1.02),
        xaxis_tickangle=-45
    )
    st.plotly_chart(fig, width="stretch")

    st.markdown("<br>", unsafe_allow_html=True)

    # --- Interaction Comparison: Jun-Aug 2020, High Media Engagement ---
    st.markdown('<div class="section-header">Interaction Comparison — High Media Engagement (Jun–Aug 2020)</div>', unsafe_allow_html=True)

    median_media = data["Media_Engagements"].median()
    jun_aug = data[
        (data["Tweet_Date"] >= "2020-06-01") &
        (data["Tweet_Date"] <= "2020-08-31") &
        (data["Media_Engagements"] > median_media)
    ].copy()

    if len(jun_aug) > 0:
        int_by_cat = jun_aug.groupby("Tweet_Category").agg(
            Likes=("Likes", "sum"),
            Retweets=("Retweets", "sum"),
            Replies=("Replies", "sum")
        ).reset_index()

        fig = go.Figure()
        fig.add_trace(go.Bar(name="Likes", x=int_by_cat["Tweet_Category"],
                             y=int_by_cat["Likes"], marker_color=COLORS["primary"]))
        fig.add_trace(go.Bar(name="Retweets", x=int_by_cat["Tweet_Category"],
                             y=int_by_cat["Retweets"], marker_color=COLORS["green"]))
        fig.add_trace(go.Bar(name="Replies", x=int_by_cat["Tweet_Category"],
                             y=int_by_cat["Replies"], marker_color=COLORS["orange"]))

        fig.update_layout(
            barmode="group", height=400, margin=dict(t=10, b=60),
            xaxis_title="Content Category",
            yaxis_title="Total Interactions",
            legend=dict(orientation="h", yanchor="bottom", y=1.02),
            xaxis_tickangle=-45
        )
        st.plotly_chart(fig, width="stretch")
    else:
        st.info("No data matches the filter criteria. Try adjusting the date range or category filters.")

    st.markdown("<br>", unsafe_allow_html=True)

    # --- App Open Impact Analysis ---
    st.markdown('<div class="section-header">App Open Impact on Engagement Rate</div>', unsafe_allow_html=True)
    st.caption("Filtered to weekday tweets posted between 9 AM – 5 PM")

    biz_hours = data[data["Is_Weekday"] & data["Is_Business_Hours"]].copy()

    app_open_yes = biz_hours[biz_hours["App_Opens"] > 0]["Engagement_Rate"].mean()
    app_open_no = biz_hours[biz_hours["App_Opens"] == 0]["Engagement_Rate"].mean()
    diff = app_open_yes - app_open_no

    col1, col2, col3 = st.columns([1, 1, 1])
    with col1:
        st.markdown(f"""
        <div class="kpi-card">
            <div class="kpi-value">{app_open_yes:.2f}%</div>
            <div class="kpi-label">Avg ER — With App Opens</div>
        </div>
        """, unsafe_allow_html=True)
    with col2:
        st.markdown(f"""
        <div class="kpi-card orange">
            <div class="kpi-value">{app_open_no:.2f}%</div>
            <div class="kpi-label">Avg ER — Without App Opens</div>
        </div>
        """, unsafe_allow_html=True)
    with col3:
        direction = "↑" if diff > 0 else "↓"
        color = "green" if diff > 0 else "red"
        st.markdown(f"""
        <div class="kpi-card {color}">
            <div class="kpi-value">{direction} {abs(diff):.2f}pp</div>
            <div class="kpi-label">Difference</div>
        </div>
        """, unsafe_allow_html=True)

    # Bar comparison
    fig = go.Figure()
    fig.add_trace(go.Bar(
        x=["With App Opens", "Without App Opens"],
        y=[app_open_yes, app_open_no],
        marker_color=[COLORS["primary"], COLORS["gray"]],
        text=[f"{app_open_yes:.2f}%", f"{app_open_no:.2f}%"],
        textposition="auto",
        textfont=dict(size=14, color="white")
    ))
    fig.update_layout(
        height=300, margin=dict(t=10, b=40),
        yaxis_title="Avg Engagement Rate (%)",
        showlegend=False
    )
    st.plotly_chart(fig, width="stretch")


# ============================================================
# PAGE 4 — INSIGHTS & RECOMMENDATIONS
# ============================================================
def page_insights(data):
    st.header("Insights & Recommendations")
    st.caption("Key findings, business insights, and strategic recommendations")

    # Summary KPIs
    total_tweets = len(data)
    total_impressions = data["Impressions"].sum()
    total_engagements = data["Engagements"].sum()
    avg_er = data["Engagement_Rate"].mean()

    render_kpi_cards([
        ("Total Tweets", f"{total_tweets:,}", ""),
        ("Total Impressions", format_number(total_impressions), "green"),
        ("Total Engagements", format_number(total_engagements), "orange"),
        ("Avg Engagement Rate", f"{avg_er:.2f}%", "purple")
    ])

    st.markdown("<br>", unsafe_allow_html=True)

    # Compute current metrics for dynamic insights
    media_er = data[data["Has_Media"] == True]["Engagement_Rate"].mean()
    no_media_er = data[data["Has_Media"] == False]["Engagement_Rate"].mean()
    media_lift = ((media_er - no_media_er) / no_media_er * 100)
    hash_er = data[data["Has_Hashtag"] == True]["Engagement_Rate"].mean()
    no_hash_er = data[data["Has_Hashtag"] == False]["Engagement_Rate"].mean()
    hash_lift = ((hash_er - no_hash_er) / no_hash_er * 100)
    lr_pct = (data["Likes"].sum() + data["Retweets"].sum()) / data["Engagements"].sum() * 100
    median_er = data["Engagement_Rate"].median()

    col1, col2 = st.columns(2)

    with col1:
        st.markdown('<div class="section-header">Key Findings</div>', unsafe_allow_html=True)
        render_insight_box(
            "Media Boosts Engagement",
            f"Tweets with media attachments achieve a <strong>{media_lift:.0f}% higher</strong> engagement rate "
            f"({media_er:.1f}% vs {no_media_er:.1f}%). This is the single most impactful content feature."
        )
        render_insight_box(
            "Hashtags Drive Discoverability",
            f"Tweets with hashtags show a <strong>{hash_lift:.0f}% engagement lift</strong> "
            f"({hash_er:.1f}% vs {no_hash_er:.1f}%). Hashtags extend reach beyond immediate followers."
        )
        render_insight_box(
            "Engagement is Passive-Dominated",
            f"Likes + Retweets account for <strong>{lr_pct:.1f}%</strong> of all engagements. "
            "The audience prefers acknowledgment and sharing over active discussion."
        )
        render_insight_box(
            "Right-Skewed Distribution",
            f"Mean ER ({avg_er:.1f}%) exceeds median ({median_er:.1f}%), "
            "confirming a small number of viral tweets disproportionately inflate the average."
        )

    with col2:
        st.markdown('<div class="section-header">Recommendations</div>', unsafe_allow_html=True)
        render_insight_box(
            "1. Mandate Media on All Tweets",
            f"With a {media_lift:.0f}% engagement lift, every tweet should include an image, video, or GIF. "
            "Build a media asset library to reduce production burden.",
            "green"
        )
        render_insight_box(
            "2. Standardize Hashtag Strategy",
            f"Hashtags deliver a {hash_lift:.0f}% lift but are used on only {data['Has_Hashtag'].mean()*100:.0f}% of tweets. "
            "Create a category-specific hashtag playbook with 2-3 relevant tags per category.",
            "green"
        )
        render_insight_box(
            "3. Invest in Conversational Content",
            f"Only {100-lr_pct:.1f}% of engagements are replies. Develop 'conversation starter' formats "
            "(questions, contrarian takes) to increase discussion engagement.",
            "orange"
        )
        render_insight_box(
            "4. Adopt Category-Specific Benchmarks",
            "A single global ER target is misleading. Set per-category benchmarks so that "
            "niche categories are evaluated against their peer group, not the global average.",
            "orange"
        )
        render_insight_box(
            "5. Build a Viral Content R&D Pipeline",
            "Analyze top-decile tweet attributes (media type, word count, timing, category) "
            "and reserve 10-15% of the content calendar for experimental 'viral-ready' posts.",
            "purple"
        )


# ============================================================
# Page Navigation
# ============================================================
page_names = {
    "Executive Overview": page_executive_overview,
    "Engagement & Content": page_engagement_content,
    "Interactions & Behavior": page_interaction_behavior,
    "Insights & Recommendations": page_insights
}

# Use st.radio for tab-like navigation at the top
selected_page = st.radio(
    "Select Page",
    options=list(page_names.keys()),
    format_func=lambda x: f"  {x}",
    horizontal=True,
    label_visibility="collapsed"
)

st.markdown("---")

# Render the selected page
page_names[selected_page](filtered_df)

# Footer
st.markdown("---")
st.caption("Twitter Engagement Analytics Dashboard | Data Analytics Internship Project | Synthetic Dataset — 5,000 Tweets")