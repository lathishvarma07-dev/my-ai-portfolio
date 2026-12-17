# Social Media Post Performance Analyzer – Test Results

## 1. Project Information

| Detail | Description |
|---|---|
| Project Name | Social Media Post Performance Analyzer |
| Developer | S Lathish Varma |
| Institution | Sathyabama Institute of Science and Technology |
| Framework | Streamlit |
| Programming Language | Python |
| Data Processing | Pandas |
| AI Integration | Groq AI |
| Dataset | `social_media_engagement_dataset.csv` |
| Dataset Records | 5,000 Posts |
| Deployment | https://social-media-attiration.streamlit.app |

---

## 2. Testing Objective

The objective of testing is to verify that the Social Media Post Performance Analyzer can:

- Launch successfully in the browser.
- Load and analyze social media engagement data from `social_media_engagement_dataset.csv`.
- Display overall engagement overview metrics and visual engagement patterns.
- Rank top-performing posts and summarize length and hashtag patterns.
- Generate AI-powered social media post ideas based on observed engagement patterns.
- Support copying generated captions and exporting ideas as JSON.

---

## 3. Test Environment

| Component | Details |
|---|---|
| Application Type | Web Application |
| Framework | Streamlit |
| Language | Python |
| Data Analysis | Pandas |
| AI Service | Groq AI |
| Input Data | `social_media_engagement_dataset.csv` |
| Dataset Size | 5,000 post records |
| Testing Method | Manual Functional Testing |

---

## 4. Test Cases and Results

| Test ID | Test Scenario | Expected Result | Actual Result | Status |
|---|---|---|---|---|
| TC01 | Launch application | Application opens with title and overview section | Social Media Engagement Studio opened with overview metrics | PASS |
| TC02 | Display engagement overview | Total posts, average rate, top post rate, and platforms shown | 5,000 posts, 11.96% average rate, 3510.46% top rate, and 6 platforms displayed | PASS |
| TC03 | Display engagement patterns | Charts for post type, day, and hour render properly | Bar charts for post type, day of week, and hour of day rendered | PASS |
| TC04 | Rank top 10 posts & patterns | Length/hashtag stats, dataset note, and top 10 table display | Stats, caption-column notice, and top 10 posts table displayed | PASS |
| TC05 | Generate AI post ideas | Clicking "Generate Ideas" produces tailored post suggestions | 5 post ideas generated across platforms, formats, and posting times | PASS |
| TC06 | Export and copy actions | Copy caption buttons and JSON export/view controls appear | Copy caption buttons and JSON download/view options available | PASS |

---

## 5. Actual Testing Results

### 5.1 Engagement Overview

| Metric | Actual Result |
|---|---:|
| Posts Analyzed | 5,000 |
| Average Engagement Rate | 11.96% |
| Top Post Rate | 3510.46% |
| Platforms | 6 |

### 5.2 Top 10 Posts Snapshot

| Post ID | Platform | Content Type | Category | Engagement Rate | Content Length | Hashtag Count | Day of Week | Hour of Day |
|---|---|---|---|---:|---:|---:|---|---:|
| POST_02510 | TikTok | Stitch | Lifestyle | 3510.46 | 525 | 7 | Friday | 8 |
| POST_02248 | TikTok | Video | Travel | 1334.84 | 96 | 3 | Monday | 1 |
| POST_01362 | Instagram | Reel | Education | 1092.18 | 356 | 11 | Saturday | 7 |
| POST_01478 | TikTok | Duet | Sports | 1078.64 | 197 | 11 | Saturday | 7 |
| POST_01373 | TikTok | Stitch | Gaming | 987.63 | 135 | 29 | Tuesday | 20 |
| POST_03870 | Instagram | Reel | Food | 939.30 | 300 | 3 | Friday | 0 |
| POST_01501 | Facebook | Video | Technology | 816.25 | 402 | 28 | Wednesday | 20 |
| POST_02569 | TikTok | Video | Business | 720.98 | 318 | 25 | Monday | 13 |
| POST_01874 | TikTok | Duet | Entertainment | 618.08 | 242 | 14 | Friday | 9 |
| POST_03002 | TikTok | Duet | Business | 606.44 | 284 | 6 | Friday | 18 |

### 5.3 Key Findings

- Across 5,000 analyzed posts, the average engagement rate was 11.96% across 6 platforms, with a peak engagement rate of 3510.46% on `POST_02510` (TikTok, Stitch, Lifestyle).
- Top-performing posts in the top-10 table had a median length of 292 characters (average 286 characters) and a median of 11 hashtags (average 13.7 hashtags).
- The dataset does not contain a caption-text column, so length and hashtag patterns are analyzed directly while question usage cannot be measured from caption text.
- TikTok appeared frequently among the highest-engagement posts alongside Instagram and Facebook entries.

---

## 6. AI-Powered Idea Generation Results

The application generated five social media post ideas grounded in platform, format, length, hashtag, and timing patterns:

1. **TikTok · Stitch** — Morning routine productivity hacks with hashtags and suggested time: Friday at 8 AM.
2. **Instagram · Reel** — Five ways to practice a new language in daily life with hashtags and suggested time: Saturday at 7 AM.
3. **TikTok · Duet** — 30-second desk cardio challenge with hashtags and suggested time: Friday at 6 PM.
4. **Facebook · Video** — AI-powered smart home gadgets overview with hashtags and suggested time: Tuesday at 8 PM.
5. **TikTok · Video** — Hidden local street food spots exploration with hashtags and suggested time: Monday at 1 AM.

Each generated idea includes a **Copy caption** button, and the section provides **Download Ideas as JSON** and **View ideas as JSON** options.

---

## 7. Screenshot Evidence

The following screenshots document the application's actual execution and generated output.

### Result 1 – Engagement Overview and Engagement Patterns

![Engagement Overview and Engagement Patterns](image-1.png)

**Observation:** Opened `https://social-media-attiration.streamlit.app` and displayed the **Social Media Engagement Studio** header, engagement overview metrics (5,000 posts analyzed, 11.96% average engagement rate, 3510.46% top post rate, 6 platforms), and bar charts for average engagement by post type, day, and hour.

### Result 2 – Top 10 Posts and Caption Patterns

![Top 10 Posts and Caption Patterns](image-2.png)

**Observation:** Displayed median/average character lengths (292 / 286 characters) and hashtag counts (11 / 13.7), noted that the dataset has no caption-text column so question usage cannot be measured, and listed the top 10 posts ranked by engagement rate.

### Result 3 – Generated Social Media Post Ideas (Ideas 1–2)

![Generated Social Media Post Ideas Part 1](image-3.png)

**Observation:** Showed the **Generate Ideas** control, **Download Ideas as JSON** and **View ideas as JSON** controls, and generated post concepts including **Idea 1: TikTok · Stitch** (Friday at 8 AM) and **Idea 2: Instagram · Reel** (Saturday at 7 AM) with copyable captions and hashtags.

### Result 4 – Generated Social Media Post Ideas (Ideas 3–5) and Footer

![Generated Social Media Post Ideas Part 2](image-4.png)

**Observation:** Displayed **Idea 3: TikTok · Duet** (Friday at 6 PM), **Idea 4: Facebook · Video** (Tuesday at 8 PM), and **Idea 5: TikTok · Video** (Monday at 1 AM) with **Copy caption** buttons and the Streamlit and Groq AI footer.

---

## 8. Testing Summary

| Metric | Result |
|---|---:|
| Total Documented Test Cases | 6 |
| Passed | 6 |
| Failed | 0 |
| Additional Edge Cases Tested | Not yet tested |
| Screenshot Evidence | 4 Images |

**Testing outcome:** All six documented functional test scenarios were successful in the captured application session.

---

## 9. Limitations and Observations

The following areas require additional testing:

- Missing caption-text column in `social_media_engagement_dataset.csv` limits text-based analysis such as question usage.
- Invalid or malformed CSV uploads and missing required columns.
- Empty datasets, missing/null values, and duplicate post records.
- Groq AI API errors, timeouts, or rate limits during idea generation.
- Very large dataset performance and JSON export validation.

AI-generated post ideas and timing suggestions are based on observed dataset patterns and should be reviewed before publishing.

---

## 10. Conclusion

The Social Media Post Performance Analyzer successfully processed the engagement dataset and demonstrated its core analytics and AI idea-generation workflows.

The application successfully:

- Loaded and summarized engagement metrics across 5,000 posts and 6 platforms.
- Visualized engagement patterns across post types, days of the week, and hours of the day.
- Ranked top-performing posts and summarized content length and hashtag patterns.
- Generated five structured social media post ideas with copy and JSON export support.

The four screenshots provide visual evidence of the live application workflow and outputs. Additional testing is recommended for error handling, edge cases, and invalid inputs.

---

**Prepared by:** S Lathish Varma  
**Institution:** Sathyabama Institute of Science and Technology  
**Project:** Social Media Post Performance Analyzer
