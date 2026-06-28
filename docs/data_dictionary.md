# Data Dictionary — Twitter Engagement Analytics Dashboard

This document provides a complete definition of every field in the Twitter Engagement Analytics dataset. Each entry includes the column name, data type, description, and business meaning to ensure consistent understanding across all project stakeholders.

---

## Identifiers & User Information

### Tweet_ID
- **Data Type**: String (Text)
- **Description**: A unique alphanumeric identifier assigned to each tweet in the dataset, formatted as "TW" followed by a 7-digit zero-padded number (e.g., TW0000001, TW0005000).
- **Business Meaning**: Serves as the primary key for each record, enabling exact tweet-level tracking, deduplication, and drill-through analysis in the dashboard. Analysts use Tweet_ID to reference specific tweets in reports and to join tweet-level data with other datasets if needed.

### User_ID
- **Data Type**: String (Text)
- **Description**: A unique alphanumeric identifier for the user who posted the tweet, formatted as "USR" followed by a 4-digit zero-padded number (e.g., USR0001, USR0040).
- **Business Meaning**: Links each tweet to its author within the dataset. Enables user-level aggregation analysis such as identifying top-performing contributors, calculating per-user engagement rates, and understanding content distribution across team members or brand accounts.

### User_Profile
- **Data Type**: String (Text)
- **Description**: The display name / handle of the Twitter user who authored the tweet (e.g., "TechGuru42", "DataSciFan", "MarketingMaven").
- **Business Meaning**: Provides a human-readable identifier for the tweet author. Used in dashboard visuals to label top-performing users, in the Top 10 Tweets table to show who created high-performing content, and in user-level analysis to assess which contributor styles resonate most with the audience.

---

## Tweet Content

### Tweet_Text
- **Data Type**: String (Text)
- **Description**: The full text content of the tweet, including any embedded URLs and hashtags. Character lengths vary based on content complexity, media presence, and link inclusions.
- **Business Meaning**: The core content being analyzed. Used for qualitative review of top-performing tweets, understanding what messaging strategies drive engagement, and providing context for quantitative metrics. Tweet text can be examined for patterns such as question usage, call-to-action phrases, or topic keywords.

### Tweet_Date
- **Data Type**: Date (YYYY-MM-DD)
- **Description**: The calendar date on which the tweet was published, ranging from January 1, 2020 to December 31, 2020.
- **Business Meaning**: Enables time-based analysis including monthly and weekly trend identification, seasonal pattern detection, and time-period filtering in the dashboard. Used to create the monthly engagement trend line chart and to apply date-range filters (e.g., June–August 2020 for the interaction comparison analysis).

### Tweet_Time
- **Data Type**: Time (HH:MM:SS)
- **Description**: The time of day at which the tweet was published, stored in 24-hour format (e.g., 14:30:00 for 2:30 PM).
- **Business Meaning**: Enables analysis of posting timing effectiveness. Used in the App Open Impact Analysis to filter tweets posted between 9:00 AM and 5:00 PM (business hours), and for understanding whether time-of-day influences engagement patterns.

### Tweet_Category
- **Data Type**: String (Categorical)
- **Description**: The content category assigned to the tweet based on its topic. One of 10 possible values: Technology, Business, Entertainment, Sports, Health, Politics, Science, Education, Lifestyle, or Travel.
- **Business Meaning**: Enables content strategy analysis by topic area. Used in the Executive Overview for category distribution visualization, in the Interaction & User Behavior page for clustered bar chart grouping, and for identifying which content verticals drive the most user interactions and highest engagement rates.

---

## Content Feature Flags

### Has_Media
- **Data Type**: Boolean (True/False)
- **Description**: Indicates whether the tweet includes a media attachment such as an image, video, or GIF.
- **Business Meaning**: A critical content strategy indicator. True means the tweet contains visual or multimedia content; False means the tweet is text-only (potentially with links or hashtags). Used extensively throughout the dashboard to compare media vs. non-media performance, create the monthly engagement trend comparison lines, and quantify the media engagement lift KPI.

### Has_Link
- **Data Type**: Boolean (True/False)
- **Description**: Indicates whether the tweet contains a hyperlink pointing to an external resource (e.g., blog post, article, product page).
- **Business Meaning**: Measures outbound linking behavior. Tweets with links may drive traffic to external properties but can experience slightly lower direct engagement on the platform itself, as users leave Twitter to access the linked content. Used to segment click-through analysis and understand the trade-off between on-platform engagement and off-platform traffic generation.

### Has_Hashtag
- **Data Type**: Boolean (True/False)
- **Description**: Indicates whether the tweet contains at least one hashtag (e.g., #Technology, #DataScience).
- **Business Meaning**: Reflects the use of discoverability features. Hashtags increase tweet visibility in search results and topic feeds, potentially expanding reach beyond existing followers. Used to measure hashtag effectiveness on engagement rates and to segment interaction analysis by hashtag usage.

---

## Core Engagement Metrics

### Likes
- **Data Type**: Integer
- **Description**: The number of times Twitter users clicked the "Like" (formerly "Favorite") button on the tweet. Values range from 0 to several thousand for high-performing tweets.
- **Business Meaning**: Represents the most common form of passive engagement, indicating that a user found the content agreeable, noteworthy, or worth bookmarking. Likes typically constitute approximately 55-65% of total engagements. Used in KPI calculations, Top 10 Tweets ranking (combined with Retweets), and interaction comparison analysis.

### Retweets
- **Data Type**: Integer
- **Description**: The number of times other Twitter users shared (retweeted) the original tweet to their own followers.
- **Business Meaning**: Represents the strongest form of organic amplification — a retweet signals that a user found the content valuable enough to share with their own audience, extending the tweet's reach beyond the original author's followers. Retweets typically constitute approximately 20-30% of total engagements. Used alongside Likes for performance ranking and as an indicator of content virality.

### Replies
- **Data Type**: Integer
- **Description**: The number of reply responses posted by other users in response to the tweet.
- **Business Meaning**: Represents active conversational engagement, indicating that the tweet sparked discussion, questions, or debate. While replies typically constitute the smallest share of engagements (~10-20%), they are often the most valuable interaction type for building community and fostering two-way communication. Used in the Page 2 scatter plot filter (Replies > 10) to identify conversation-generating tweets.

### Impressions
- **Data Type**: Integer
- **Description**: The total number of times the tweet was displayed on users' screens (timelines, search results, profile pages), regardless of whether the user interacted with it.
- **Business Meaning**: Represents the top-of-funnel reach metric — how many eyeballs saw the content. Impressions are influenced by follower count, posting timing, algorithmic placement, and content virality. Used as the denominator in Engagement Rate calculations and as a standalone KPI on the Executive Overview to communicate total audience reach.

### Engagements
- **Data Type**: Integer
- **Description**: The total number of engagement actions on the tweet, calculated as the sum of Likes, Retweets, and Replies (Engagements = Likes + Retweets + Replies).
- **Business Meaning**: The primary measure of content interaction, combining all user response types into a single metric. Used as a KPI on the Executive Overview, as the performance metric for Top 10 Tweets ranking, and as the numerator in Engagement Rate calculations. Provides a holistic view of how actively the audience responded to each piece of content.

### Engagement_Rate
- **Data Type**: Float (Percentage)
- **Description**: The engagement percentage calculated as (Engagements / Impressions) × 100. Values typically range from 0.1% to 15%, with most tweets falling between 2% and 8%.
- **Business Meaning**: The single most important efficiency metric in the dataset, measuring what proportion of impressions converted into actual user interactions. A higher engagement rate indicates that the content resonated well with the audience that saw it. Used as a KPI card value, a scatter plot highlight threshold (>5%), a monthly trend metric, and a comparison metric across media, hashtag, and app-open segments.

---

## Media-Specific Metrics

### Media_Views
- **Data Type**: Integer
- **Description**: The number of times the media attachment (image, video, or GIF) included in the tweet was viewed. This value is 0 for tweets without media (Has_Media = False).
- **Business Meaning**: Measures the visibility of visual content within tweets. Media views are typically a subset of total impressions (15-45% based on the dataset distribution), as not every user who sees a tweet will view or play its media. Used in the Page 2 scatter plot (x-axis) alongside Media Engagements to analyze the relationship between media visibility and user interaction with media content.

### Media_Engagements
- **Data Type**: Integer
- **Description**: The number of engagement actions specifically related to the media attachment, such as video plays, image expansions, or GIF views. This value is 0 for tweets without media (Has_Media = False).
- **Business Meaning**: Measures how actively users interact with visual content beyond simply seeing it. Media engagements are typically a small fraction of media views (5-15%), representing users who took an extra step to expand, play, or interact with the media. Used in the Page 2 scatter plot (y-axis) to identify tweets where media visibility effectively translates into media interaction, and as a filter condition (above median) for interaction comparison analysis.

---

## Click & Interaction Metrics

### URL_Clicks
- **Data Type**: Integer
- **Description**: The number of times users clicked on hyperlinks embedded in the tweet. This value is 0 for tweets without links (Has_Link = False).
- **Business Meaning**: Measures off-platform traffic generation — how effectively the tweet drove users to visit external websites. URL clicks represent a high-intent action, as the user actively chose to leave Twitter to access the linked content. Used in the Page 3 clustered bar chart to compare click behavior across tweet categories.

### Profile_Clicks
- **Data Type**: Integer
- **Description**: The number of times users clicked on the tweet author's profile name or avatar from the tweet.
- **Business Meaning**: Measures profile discovery — how effectively the tweet generated interest in the author. Profile clicks indicate that the content prompted users to learn more about the person or brand behind the tweet, potentially leading to new follower acquisition. Used in the Page 3 clustered bar chart alongside URL Clicks and Hashtag Clicks to understand the full click behavior landscape.

### Hashtag_Clicks
- **Data Type**: Integer
- **Description**: The number of times users clicked on hashtags included in the tweet to explore that hashtag's feed. This value is 0 for tweets without hashtags (Has_Hashtag = False).
- **Business Meaning**: Measures topic exploration behavior — how effectively the tweet's hashtags drove users to discover related content. Hashtag clicks indicate audience interest in the broader topic, not just the specific tweet. Used in the Page 3 clustered bar chart to compare which content categories generate the most topic exploration.

### App_Opens
- **Data Type**: Integer
- **Description**: The number of times the tweet triggered a Twitter app open event, where a user who saw the tweet (e.g., in a notification or email) opened the Twitter application as a result.
- **Business Meaning**: Measures the tweet's ability to drive users back to the Twitter platform. App opens represent a re-engagement signal, indicating that the tweet was compelling enough to bring users into the app. Used in the Page 3 App Open Impact Analysis to compare engagement rates between tweets that generated app opens and those that did not, specifically for weekday business-hours tweets.

---

## Text Metrics

### Word_Count
- **Data Type**: Integer
- **Description**: The number of words in the tweet text, calculated by splitting the text on whitespace boundaries.
- **Business Meaning**: Provides a measure of content length and complexity. Shorter tweets may be more scannable and shareable, while longer tweets may convey more detailed information. Used for correlation analysis with engagement metrics to determine optimal tweet length.

### Character_Count
- **Data Type**: Integer
- **Description**: The total number of characters in the tweet text, including spaces, URLs, and hashtags.
- **Business Meaning**: A precise measure of content length relative to Twitter's character limits. Can be used to analyze whether tweets near the character limit perform differently than shorter ones, and to ensure compliance with platform constraints. Used alongside Word_Count for text analysis.