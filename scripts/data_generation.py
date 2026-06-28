"""
Twitter Engagement Analytics Dashboard — Synthetic Dataset Generator
=====================================================================
This script generates a realistic synthetic Twitter dataset with 5,000 tweet records.
The dataset is designed to support a Power BI analytics dashboard project.

Author: Data Analyst Intern
Date: 2026-06-25
"""

import pandas as pd
import numpy as np
from datetime import datetime, timedelta
import random
import os

# ============================================================
# Configuration
# ============================================================
RANDOM_SEED = 42
NUM_RECORDS = 5000
OUTPUT_DIR = os.path.join(os.path.dirname(os.path.dirname(__file__)), "data", "raw")
OUTPUT_FILE = os.path.join(OUTPUT_DIR, "twitter_engagement_data.csv")

np.random.seed(RANDOM_SEED)
random.seed(RANDOM_SEED)

# ============================================================
# Reference Data
# ============================================================

USER_PROFILES = [
    "TechGuru42", "DataSciFan", "MarketingMaven", "CodeNinja_dev",
    "AnalyticsPro", "SocialMediaGuru", "CloudArchitect", "AI_Explorer",
    "BizIntelligence", "DevOpsQueen", "StartupSteve", "ProductMgr_Jen",
    "GrowthHacker", "UX_Researcher", "DataViz_Liz", "ML_Engineer_Sam",
    "TechJournalist", "StartupFounder", "VentureCap_Kim", "OpenSourceDev",
    "Pythonista_Mike", "RStatsNerd", "TableauMaster", "PowerBI_Wizard",
    "SQLQueen", "ETL_Specialist", "DataGovernor", "PrivacyPro",
    "CloudNativeDev", "AgileCoach_Priya", "ScrumMaster_Jay", "SRE_Engineer",
    "CyberSec_Alex", "BlockchainDev", "IoT_Enthusiast", "AR_VR_Creator",
    "GameDev_Ryan", "MobileDev_Sara", "FrontendDev_Tom", "BackendDev_Amy"
]

TWEET_CATEGORIES = [
    "Technology", "Business", "Entertainment", "Sports",
    "Health", "Politics", "Science", "Education",
    "Lifestyle", "Travel"
]

TWEET_TEMPLATES = {
    "Technology": [
        "Just discovered an amazing new framework that's changing how we build web apps. The developer experience is incredible!",
        "AI is transforming the way we approach software testing. Here's what I learned after 6 months of using AI-assisted QA.",
        "Cloud computing costs can spiral out of control if you're not careful. Here are 5 optimization strategies that saved us 40%.",
        "The future of programming is declarative. After working with Rust and Haskell, I'm convinced imperative style is on the way out.",
        "Just deployed a microservice architecture that handles 10x our previous load with half the infrastructure cost.",
        "TypeScript has completely changed how I write JavaScript. If you haven't made the switch yet, here's why you should.",
        "Kubernetes isn't as scary as it looks. I put together a beginner-friendly guide to getting started with container orchestration.",
        "The debate between SQL and NoSQL is outdated. Modern applications need both, and here's how to use them together effectively.",
        "Edge computing is the next big thing in web performance. Our CDN-based approach reduced latency by 65%.",
        "Just attended an incredible talk on WebAssembly. The performance gains for compute-heavy web apps are remarkable."
    ],
    "Business": [
        "Remote work isn't just a perk anymore — it's a competitive advantage. Our team's productivity increased 23% since going fully remote.",
        "Startups need to focus on unit economics before chasing growth. Here's the framework we use to track our path to profitability.",
        "Customer retention is 5x cheaper than acquisition. Here are the 3 strategies that helped us reduce churn by 30%.",
        "The best business decisions come from data, not gut feelings. Here's how we built our data-driven culture from scratch.",
        "Negotiation tip: Always anchor high but be prepared to walk away. This single mindset shift transformed our vendor relationships.",
        "Building a brand isn't about logos and colors — it's about consistently delivering on a promise. Here's our story.",
        "The lean startup methodology still works in 2020. Here's how we validated our MVP in just 3 weeks with minimal investment.",
        "Diversity in leadership isn't just the right thing to do — diverse teams outperform by 35%. Here's how we built ours.",
        "Pricing strategy is the most underutilized growth lever. We doubled revenue by implementing value-based pricing.",
        "The subscription economy is booming. Here are 4 key metrics every subscription business must track religiously."
    ],
    "Entertainment": [
        "Just finished binge-watching the new season and I'm still processing that finale. The writing this season has been absolutely phenomenal.",
        "Movie theaters aren't going anywhere, but streaming is clearly winning the content war. Here's my take on the future of entertainment.",
        "The music industry's shift to independent artists is the most exciting trend I've seen in years. Fans are connecting directly with creators.",
        "Podcasting is the new blogging. Everyone should start one — here's my complete guide to launching your first podcast in 30 days.",
        "Video games are now the largest entertainment industry by revenue. The cultural impact is undeniable and growing every year.",
        "That new album drop was absolutely fire. Every single track is a banger from start to finish.",
        "The rise of short-form content is changing how stories are told. TikTok creators are the new Hollywood directors.",
        "Just attended an incredible live concert. There's nothing quite like the energy of a live performance. Music really does heal.",
        "The documentary genre is having its golden age. Here are 5 documentaries that completely changed how I see the world.",
        "Virtual concerts and live streaming events are here to stay. The accessibility they provide is game-changing for global audiences."
    ],
    "Sports": [
        "The comeback was absolutely incredible. Down 3-1 and they pulled it off. This team has the heart of champions.",
        "Analytics in sports has completely changed how teams draft and develop players. Moneyball was just the beginning.",
        "Home workout routines have come a long way. Here's a 30-day fitness challenge that requires zero equipment.",
        "The mental health aspect of professional sports deserves way more attention. Athletes are speaking up and it's making a difference.",
        "Youth sports participation is declining and that's a real problem. Here's why we need to invest in grassroots programs.",
        "The transfer window is always exciting. This year's moves could completely reshape the competitive landscape.",
        "Esports continues to grow at an incredible rate. Prize pools now rival traditional sports, and the audience is massive.",
        "Nutrition science in sports has evolved dramatically. Here's what elite athletes are actually eating in 2020.",
        "The underdog story never gets old. This team proves that heart and teamwork can overcome any talent gap.",
        "Injury prevention should be the #1 priority for all athletes. Here's the latest research on staying healthy season-round."
    ],
    "Health": [
        "Sleep is the most underrated performance enhancer. After optimizing my sleep schedule, my focus and productivity skyrocketed.",
        "Mental health awareness has improved significantly, but we still have a long way to go. Here's how you can help.",
        "The Mediterranean diet continues to show incredible health benefits. Here's a simple 7-day meal plan to get started.",
        "Regular exercise is the closest thing we have to a wonder drug. Just 30 minutes a day can transform your health.",
        "Mindfulness meditation isn't just a trend — the neuroscience backs it up. Here's what happens to your brain after 8 weeks.",
        "Hydration affects everything from cognitive performance to physical endurance. Most people are walking around dehydrated.",
        "The gut-brain connection is fascinating. What you eat directly impacts your mood and mental clarity.",
        "Preventive healthcare saves lives and money. Here are the 5 screenings every adult should schedule this year.",
        "Workplace wellness programs have a 6:1 ROI. If your company doesn't have one, here's how to make the case.",
        "Digital health tools are making healthcare more accessible than ever. Telemedicine is here to stay and evolving rapidly."
    ],
    "Politics": [
        "Civic engagement is at an all-time high. Voter turnout in recent elections shows that people want their voices heard.",
        "Transparency in government is essential for democracy. Open data initiatives are making real progress around the world.",
        "Public policy decisions have real impacts on people's daily lives. Understanding the policy process empowers citizens.",
        "Digital literacy is becoming a critical civic skill. Here's why media literacy education should be in every school.",
        "Bipartisan cooperation on infrastructure investment shows that progress is still possible when both sides work together.",
        "Local elections often have the most direct impact on communities. Know your local candidates and their positions.",
        "Government technology modernization is long overdue. Here's how digital transformation can improve public services.",
        "Campaign finance reform remains one of the most important issues of our time. Money in politics affects everyone.",
        "The census plays a crucial role in resource allocation and representation. An accurate count benefits every community.",
        "Civic tech is an emerging field that uses technology to improve government services and citizen engagement."
    ],
    "Science": [
        "CRISPR gene editing is advancing faster than anyone predicted. The potential to cure genetic diseases is within reach.",
        "Space exploration is entering a new golden age. Commercial spaceflight is making the cosmos more accessible than ever.",
        "Climate science data is clear — we need urgent action. Here's what the latest research tells us about our window of opportunity.",
        "The James Webb Space Telescope is revealing the universe in ways we never imagined. Every new image is breathtaking.",
        "Quantum computing is moving from theory to practice. The implications for cryptography and drug discovery are enormous.",
        "Ocean exploration has revealed species we never knew existed. We've mapped more of Mars than our own ocean floor.",
        "Renewable energy costs continue to drop dramatically. Solar and wind are now the cheapest sources of new electricity.",
        "Neuroscience research is uncovering the mysteries of consciousness. The brain remains the most complex object in the known universe.",
        "Vaccine development has been revolutionized by mRNA technology. The speed of COVID-19 vaccine development was unprecedented.",
        "Citizen science projects are enabling anyone to contribute to real research. Here are 10 projects you can join today."
    ],
    "Education": [
        "Online learning has democratized access to education. Here are the best free resources for learning data science in 2020.",
        "Project-based learning produces deeper understanding than traditional lectures. Here's how to implement it effectively.",
        "STEM education for young children sets the foundation for future innovation. Early exposure makes a huge difference.",
        "The flipped classroom model is gaining traction for good reason. Students engage more when class time is interactive.",
        "Critical thinking should be taught explicitly at every level. Here's a framework for developing analytical skills in students.",
        "Learning to code teaches much more than programming — it develops problem-solving, creativity, and logical thinking skills.",
        "Mentorship is the most undervalued element of professional development. Here's how to find and be a great mentor.",
        "Higher education needs to adapt to the changing job market. Here's what employers actually want from new graduates.",
        "The science of learning tells us that spaced repetition and active recall are the most effective study techniques.",
        "Education technology is bridging gaps in access and personalization. AI tutors are showing remarkable results in early trials."
    ],
    "Lifestyle": [
        "Minimalism isn't about having less — it's about making room for what truly matters. Here's my 30-day decluttering challenge.",
        "Morning routines set the tone for the entire day. After experimenting for months, here's the routine that stuck.",
        "Cooking at home saves money and is healthier than eating out. Here are 10 easy meals that take under 30 minutes.",
        "The slow living movement is a necessary counterbalance to hustle culture. Here's how intentional living changed my life.",
        "Financial literacy should be taught in every school. Here are the 7 money rules I wish I learned earlier.",
        "Sustainable fashion is more accessible than ever. Here's how to build a wardrobe that's both stylish and eco-friendly.",
        "Digital wellness matters more than ever. Setting boundaries with technology improved my relationships and mental health.",
        "Journaling is one of the most powerful self-reflection tools. Here are 5 journaling prompts that changed my perspective.",
        "Community connections are essential for well-being. Here's how to build meaningful relationships in the digital age.",
        "Work-life balance isn't a myth — it requires intentional design. Here's the framework that works for me."
    ],
    "Travel": [
        "Solo travel is one of the most transformative experiences you can have. Here's my complete guide to planning your first trip.",
        "Sustainable tourism is the future of travel. Here's how to explore the world responsibly and leave positive impacts.",
        "Hidden gems are always better than tourist traps. Here are 10 incredible destinations that most travelers overlook.",
        "Travel on a budget doesn't mean compromising on experience. Here's how I explored Southeast Asia for $30 a day.",
        "The digital nomad lifestyle is more achievable than you think. Here's what you need to know before taking the leap.",
        "Cultural immersion makes travel meaningful. Here's how to connect with local communities beyond the guidebook.",
        "Road trips offer the freedom that no other travel method can match. Here's the ultimate cross-country itinerary.",
        "Travel photography tells stories that words alone cannot. Here are tips for capturing authentic moments on your journeys.",
        "Ecotourism is providing economic incentives for conservation. Here are destinations where your visit directly protects wildlife.",
        "The best travel experiences are often unplanned. Embrace spontaneity and let the journey surprise you."
    ]
}

HASHTAGS = {
    "Technology": ["#Tech", "#AI", "#Coding", "#DataScience", "#Cloud", "#DevOps", "#WebDev", "#MachineLearning"],
    "Business": ["#Business", "#Startup", "#Leadership", "#Growth", "#Innovation", "#Strategy", "#Marketing", "#Sales"],
    "Entertainment": ["#Entertainment", "#Movies", "#Music", "#Gaming", "#Streaming", "#PopCulture", "#Netflix", "#Comedy"],
    "Sports": ["#Sports", "#Fitness", "#NBA", "#NFL", "#Soccer", "#Workout", "#Olympics", "#Esports"],
    "Health": ["#Health", "#Wellness", "#MentalHealth", "#Nutrition", "#Fitness", "#SelfCare", "#Mindfulness", "#Medicine"],
    "Politics": ["#Politics", "#Democracy", "#CivicEngagement", "#Policy", "#Government", "#Voting", "#Transparency", "#Reform"],
    "Science": ["#Science", "#Research", "#Space", "#Climate", "#Physics", "#Biology", "#STEM", "#Discovery"],
    "Education": ["#Education", "#Learning", "#EdTech", "#STEMeducation", "#OnlineLearning", "#Teaching", "#Students", "#Knowledge"],
    "Lifestyle": ["#Lifestyle", "#Minimalism", "#Wellness", "#Productivity", "#Finance", "#Sustainability", "#SelfImprovement", "#Mindset"],
    "Travel": ["#Travel", "#Adventure", "#Wanderlust", "#Explore", "#SoloTravel", "#SustainableTravel", "#Photography", "#Backpacking"]
}


def generate_tweet_text(category: str, has_media: bool, has_link: bool, has_hashtag: bool) -> str:
    """Generate a realistic tweet text based on category and flags."""
    template = random.choice(TWEET_TEMPLATES[category])
    
    # Append link placeholder
    if has_link:
        link_domains = ["bit.ly", "ow.ly", "tinyurl.com", "medium.com", "techcrunch.com"]
        template += f" https://{random.choice(link_domains)}/xyz123"
    
    # Append hashtag
    if has_hashtag:
        tag = random.choice(HASHTAGS[category])
        template += f" {tag}"
    
    return template


def generate_dataset(n: int) -> pd.DataFrame:
    """
    Generate a synthetic Twitter engagement dataset with n records.
    
    Each record represents a tweet with engagement metrics.
    Distributions are designed to be realistic and support dashboard analysis.
    """
    print(f"Generating {n} synthetic tweet records...")
    
    # --- Base fields ---
    tweet_ids = [f"TW{str(i+1).zfill(7)}" for i in range(n)]
    user_ids = [f"USR{str(random.randint(1, 40)).zfill(4)}" for _ in range(n)]
    user_profiles = [random.choice(USER_PROFILES) for _ in range(n)]
    
    # --- Dates: spread across Jan 2020 – Dec 2020 ---
    start_date = datetime(2020, 1, 1)
    end_date = datetime(2020, 12, 31)
    date_range_days = (end_date - start_date).days
    
    tweet_dates = [start_date + timedelta(days=random.randint(0, date_range_days)) for _ in range(n)]
    tweet_times = [datetime(2020, 1, 1, hour=random.randint(0, 23), 
                           minute=random.randint(0, 59),
                           second=random.randint(0, 59)).time() for _ in range(n)]
    
    # --- Categories with realistic distribution ---
    # Some categories more common than others
    category_weights = [0.18, 0.15, 0.12, 0.10, 0.10, 0.08, 0.09, 0.08, 0.05, 0.05]
    tweet_categories = np.random.choice(TWEET_CATEGORIES, size=n, p=category_weights)
    
    # --- Boolean flags ---
    has_media = np.random.choice([True, False], size=n, p=[0.55, 0.45])
    has_link = np.random.choice([True, False], size=n, p=[0.40, 0.60])
    has_hashtag = np.random.choice([True, False], size=n, p=[0.65, 0.35])
    
    # --- Tweet text generation ---
    tweet_texts = [
        generate_tweet_text(cat, media, link, hashtag)
        for cat, media, link, hashtag in zip(tweet_categories, has_media, has_link, has_hashtag)
    ]
    
    # --- Word count and character count from generated text ---
    word_counts = np.array([len(text.split()) for text in tweet_texts])
    char_counts = np.array([len(text) for text in tweet_texts])
    
    # --- Impressions: log-normal distribution, realistic spread ---
    # Most tweets get modest impressions, a few go viral
    impressions = np.random.lognormal(mean=7.5, sigma=1.2, size=n).astype(int)
    impressions = np.clip(impressions, 100, 500000)
    
    # --- Engagement metrics correlated with impressions and content features ---
    # Base engagement rate: typically 0.5% to 5%
    base_engagement_rate = np.random.beta(a=2, b=50, size=n)  # peaks around 2-4%
    
    # Boost for media tweets
    media_boost = np.where(has_media, np.random.uniform(1.2, 1.8, n), 1.0)
    
    # Boost for hashtag tweets
    hashtag_boost = np.where(has_hashtag, np.random.uniform(1.1, 1.4, n), 1.0)
    
    # Boost for link tweets (links can reduce engagement slightly)
    link_effect = np.where(has_link, np.random.uniform(0.85, 1.0, n), 1.0)
    
    # Category effect (some categories get more engagement)
    category_multipliers = {
        "Technology": 1.3, "Entertainment": 1.4, "Sports": 1.2,
        "Health": 1.1, "Science": 1.15, "Education": 1.0,
        "Business": 1.05, "Lifestyle": 1.1, "Politics": 1.25, "Travel": 1.15
    }
    cat_boost = np.array([category_multipliers[cat] for cat in tweet_categories])
    
    # Final engagement rate
    engagement_rates = base_engagement_rate * media_boost * hashtag_boost * link_effect * cat_boost
    engagement_rates = np.clip(engagement_rates, 0.001, 0.15)  # Cap between 0.1% and 15%
    
    # Total engagements from rate
    engagements = (impressions * engagement_rates).astype(int)
    
    # --- Break down engagements into likes, retweets, replies ---
    # Typical ratio: likes ~60%, retweets ~25%, replies ~15%
    like_ratio = np.random.beta(a=5, b=3, size=n)  # ~60% likes
    retweet_ratio = np.random.beta(a=2, b=5, size=n)  # ~25% retweets
    # replies get the remainder
    
    likes = (engagements * like_ratio).astype(int)
    retweets = (engagements * retweet_ratio).astype(int)
    replies = np.maximum(engagements - likes - retweets, 0)
    
    # Ensure no negative values and small corrections
    total_calc = likes + retweets + replies
    correction = engagements - total_calc
    likes = likes + correction  # assign any remainder to likes
    
    # --- Media metrics (only for tweets with media) ---
    media_views = np.where(
        has_media,
        (impressions * np.random.uniform(0.15, 0.45, n)).astype(int),
        0
    )
    media_engagements = np.where(
        has_media,
        (media_views * np.random.beta(2, 20, n)).astype(int),
        0
    )
    
    # --- Click metrics ---
    url_clicks = np.where(
        has_link,
        (impressions * np.random.beta(1, 40, n)).astype(int),
        0
    )
    profile_clicks = (impressions * np.random.beta(1, 30, n)).astype(int)
    hashtag_clicks = np.where(
        has_hashtag,
        (impressions * np.random.beta(1, 35, n)).astype(int),
        0
    )
    
    # --- App Opens ---
    # ~30% of tweets generate app opens, correlated with engagement
    has_app_opens = np.random.choice([True, False], size=n, p=[0.30, 0.70])
    app_opens = np.where(
        has_app_opens,
        (engagements * np.random.uniform(0.05, 0.25, n)).astype(int),
        0
    )
    
    # --- Build DataFrame ---
    # Recalculate Engagement_Rate from final values to ensure consistency
    # (avoids rounding mismatches between pre-round rates and post-round engagements)
    engagement_rate_final = np.round((engagements / impressions) * 100, 2)
    # Handle division edge case: where impressions = 0 (shouldn't happen due to clip, but safe)
    engagement_rate_final = np.where(impressions > 0, engagement_rate_final, 0.0)

    df = pd.DataFrame({
        "Tweet_ID": tweet_ids,
        "User_ID": user_ids,
        "User_Profile": user_profiles,
        "Tweet_Text": tweet_texts,
        "Tweet_Date": tweet_dates,
        "Tweet_Time": tweet_times,
        "Tweet_Category": tweet_categories,
        "Has_Media": has_media,
        "Has_Link": has_link,
        "Has_Hashtag": has_hashtag,
        "Likes": likes,
        "Retweets": retweets,
        "Replies": replies,
        "Impressions": impressions,
        "Engagements": engagements,
        "Engagement_Rate": engagement_rate_final,
        "Media_Views": media_views,
        "Media_Engagements": media_engagements,
        "URL_Clicks": url_clicks,
        "Profile_Clicks": profile_clicks,
        "Hashtag_Clicks": hashtag_clicks,
        "App_Opens": app_opens,
        "Word_Count": word_counts,
        "Character_Count": char_counts
    })
    
    return df


def main():
    """Main function: generate dataset and save to CSV."""
    print("=" * 60)
    print("Twitter Engagement Analytics — Dataset Generator")
    print("=" * 60)
    
    # Generate dataset
    df = generate_dataset(NUM_RECORDS)
    
    # Ensure output directory exists
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    
    # Save to CSV
    df.to_csv(OUTPUT_FILE, index=False, date_format="%Y-%m-%d")
    print(f"\nDataset saved to: {OUTPUT_FILE}")
    print(f"Total records: {len(df)}")
    print(f"Columns: {len(df.columns)}")
    print(f"\nColumn names:")
    for col in df.columns:
        print(f"  - {col} ({df[col].dtype})")
    
    # Quick summary stats
    print(f"\n--- Quick Summary ---")
    print(f"Date range: {df['Tweet_Date'].min().date()} to {df['Tweet_Date'].max().date()}")
    print(f"Unique users: {df['User_ID'].nunique()}")
    print(f"Unique profiles: {df['User_Profile'].nunique()}")
    print(f"Categories: {df['Tweet_Category'].nunique()}")
    print(f"Tweets with media: {df['Has_Media'].sum()} ({df['Has_Media'].mean()*100:.1f}%)")
    print(f"Tweets with links: {df['Has_Link'].sum()} ({df['Has_Link'].mean()*100:.1f}%)")
    print(f"Tweets with hashtags: {df['Has_Hashtag'].sum()} ({df['Has_Hashtag'].mean()*100:.1f}%)")
    print(f"Total impressions: {df['Impressions'].sum():,.0f}")
    print(f"Total engagements: {df['Engagements'].sum():,.0f}")
    print(f"Average engagement rate: {df['Engagement_Rate'].mean():.2f}%")
    print(f"Median engagement rate: {df['Engagement_Rate'].median():.2f}%")
    print(f"\nDataset generation complete!")


if __name__ == "__main__":
    main()