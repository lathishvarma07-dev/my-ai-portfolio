# Slide Outline: Social Media Post Performance Analyzer

**Project:** Social Media Post Performance Analyzer (Social Media Engagement Studio)  
**Presented by:** S Lathish Varma  
**Institution:** Sathyabama Institute of Science and Technology  
**Course:** B.E. Computer Science and Engineering  
**Technology:** Python, Streamlit, Pandas, Plotly, Groq API  

## Slide 1: Title
- Social Media Post Performance Analyzer
- S Lathish Varma | B.E. CSE, Sathyabama Institute of Science and Technology
- Live Demo: [https://social-media-attiration.streamlit.app/](https://social-media-attiration.streamlit.app/)

## Slide 2: The Problem
- Understanding what drives social media engagement across platforms and formats is difficult.
- Manually reviewing engagement metrics across thousands of posts takes time.
- Goal: Turn engagement data into clear performance trends and actionable content ideas.

## Slide 3: The Solution
- Analyze engagement data from `social_media_engagement_dataset.csv` (5,000 posts across 6 platforms).
- Compare performance across post types, days of the week, and hours of the day.
- Generate 5 AI-assisted social media post ideas with copy and JSON export support.

## Slide 4: Technology Stack
- Python and Pandas for data loading, aggregation, and statistical summaries.
- Streamlit and Plotly for the interactive web dashboard and charts.
- Groq API with `python-dotenv` for AI-powered post idea generation.

## Slide 5: Application Workflow
- Load `social_media_engagement_dataset.csv` and compute engagement overview metrics.
- Display bar charts for average engagement by post type, day, and hour.
- Show top 10 posts along with character length and hashtag count summaries.
- Generate 5 post ideas via Groq AI and copy captions or download JSON.

## Slide 6: Key Features and AI Analysis
- Overview metrics: 5,000 posts analyzed, 11.96% average engagement rate, 3510.46% top post rate, and 6 platforms.
- Top 10 posts table with content length, hashtag count, day of week, and posting hour.
- AI-generated post ideas tailored to platform, format, hashtags, and posting time.

## Slide 7: Responsible AI and Limitations
- The dataset lacks a caption-text column, so length and hashtag patterns are analyzed while question usage cannot be measured.
- Descriptive engagement patterns do not guarantee future post virality.
- AI-generated captions and posting times should be reviewed before publishing.

## Slide 8: Outcome and Lessons Learned
- Built and deployed Social Media Post Performance Analyzer on Streamlit Community Cloud.
- Combined Pandas analytics, interactive charts, and Groq AI content generation.
- Future enhancements: caption text/sentiment analysis, predictive engagement scoring, and additional export formats.

## Project Links

- **Live Application:** [https://social-media-attiration.streamlit.app/](https://social-media-attiration.streamlit.app/)
- **GitHub:** [https://github.com/lathishvarma07-dev/my-ai-portfolio](https://github.com/lathishvarma07-dev/my-ai-portfolio)

**Key Takeaway:** The application turns social media engagement data into clear performance patterns and AI-assisted content ideas.
