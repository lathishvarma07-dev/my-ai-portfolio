import html
import json
import os
from pathlib import Path

import pandas as pd
import streamlit as st
import streamlit.components.v1 as components
from dotenv import load_dotenv
from groq import APIError, Groq


load_dotenv()

DATASET_PATH = Path(__file__).with_name("social_media_engagement_dataset.csv")
REQUIRED_COLUMNS = {
    "Platform",
    "Content_Type",
    "Engagement_Rate",
    "Content_Length",
    "Hashtag_Count",
    "Day_of_Week",
    "Hour_of_Day",
}
DAYS_OF_WEEK = [
    "Monday",
    "Tuesday",
    "Wednesday",
    "Thursday",
    "Friday",
    "Saturday",
    "Sunday",
]

st.set_page_config(page_title="Social Media Engagement Studio", page_icon="📊", layout="wide")
st.title("Social Media Engagement Studio")
st.caption("Explore what works, then create data-informed post ideas.")

try:
    df = pd.read_csv(DATASET_PATH)
except (OSError, pd.errors.ParserError, UnicodeDecodeError) as error:
    st.error(f"Could not load the project dataset: {error}")
    st.stop()

missing_columns = REQUIRED_COLUMNS.difference(df.columns)
if missing_columns:
    st.error(f"The dataset is missing required columns: {', '.join(sorted(missing_columns))}")
    st.stop()

for column in ["Engagement_Rate", "Content_Length", "Hashtag_Count", "Hour_of_Day"]:
    df[column] = pd.to_numeric(df[column], errors="coerce")

df = df.dropna(subset=["Engagement_Rate", "Content_Length", "Hashtag_Count"])
if df.empty:
    st.error("The dataset has no rows with usable engagement, length, and hashtag values.")
    st.stop()

top_posts = df.nlargest(10, "Engagement_Rate").copy()
caption_column = next(
    (column for column in df.columns if column.lower() in {"caption", "content", "post_text"}),
    None,
)

st.subheader("Engagement overview")
metric_columns = st.columns(4)
metric_columns[0].metric("Posts analyzed", f"{len(df):,}")
metric_columns[1].metric("Average engagement rate", f"{df['Engagement_Rate'].mean():.2f}%")
metric_columns[2].metric("Top post rate", f"{top_posts['Engagement_Rate'].max():.2f}%")
metric_columns[3].metric("Platforms", str(df["Platform"].nunique()))

chart_columns = st.columns(3)

with chart_columns[0]:
    st.markdown("**Average engagement by post type**")
    by_type = (
        df.groupby("Content_Type")["Engagement_Rate"]
        .mean()
        .sort_values(ascending=False)
        .rename("Average engagement rate (%)")
    )
    st.bar_chart(by_type)

with chart_columns[1]:
    st.markdown("**Average engagement by day**")
    by_day = df.groupby("Day_of_Week")["Engagement_Rate"].mean().reindex(DAYS_OF_WEEK)
    st.bar_chart(by_day.rename("Average engagement rate (%)"))

with chart_columns[2]:
    st.markdown("**Average engagement by hour**")
    by_hour = (
        df.dropna(subset=["Hour_of_Day"])
        .groupby("Hour_of_Day")["Engagement_Rate"]
        .mean()
        .reindex(range(24))
    )
    st.bar_chart(by_hour.rename("Average engagement rate (%)"))

st.subheader("Top 10 posts and caption patterns")
st.caption("Posts are ranked by engagement rate.")
pattern_columns = st.columns(4)
pattern_columns[0].metric(
    "Median length",
    f"{top_posts['Content_Length'].median():.0f} characters",
)
pattern_columns[1].metric(
    "Average length",
    f"{top_posts['Content_Length'].mean():.0f} characters",
)
pattern_columns[2].metric(
    "Median hashtags",
    f"{top_posts['Hashtag_Count'].median():.0f}",
)
pattern_columns[3].metric(
    "Average hashtags",
    f"{top_posts['Hashtag_Count'].mean():.1f}",
)

if caption_column:
    questions = top_posts[caption_column].fillna("").astype(str).str.contains(r"\?", regex=True)
    st.info(f"{int(questions.sum())} of the top 10 captions contain a question.")
else:
    st.info(
        "The supplied dataset has no caption-text column. Length and hashtag patterns are "
        "available, but question usage cannot be measured from this data."
    )

display_columns = [
    column
    for column in [
        "Post_ID",
        "Platform",
        "Content_Type",
        "Category",
        "Engagement_Rate",
        "Content_Length",
        "Hashtag_Count",
        "Day_of_Week",
        "Hour_of_Day",
    ]
    if column in top_posts.columns
]
st.dataframe(
    top_posts[display_columns].reset_index(drop=True),
    use_container_width=True,
    hide_index=True,
)

st.subheader("Generate 5 post ideas")
st.caption(
    "Ideas use the top posts' platform, format, length, hashtag, and timing patterns. "
    "Because the CSV does not include actual captions, the generated writing style is "
    "guided by those measurable patterns rather than caption examples."
)

if st.button("Generate ideas", type="primary"):
    api_key = os.environ.get("GROQ_API_KEY")
    if not api_key:
        st.error("GROQ_API_KEY is not set. Add it to your .env file, then restart Streamlit.")
    else:
        best_slots = (
            df.dropna(subset=["Hour_of_Day"])
            .groupby(["Day_of_Week", "Hour_of_Day"])["Engagement_Rate"]
            .mean()
            .sort_values(ascending=False)
            .head(5)
        )
        timing_options = [
            f"{day} at {int(hour) % 12 or 12} {'AM' if int(hour) < 12 else 'PM'}"
            for day, hour in best_slots.index
        ]
        top_post_context = top_posts[
            [
                column
                for column in [
                    "Platform",
                    "Content_Type",
                    "Category",
                    "Engagement_Rate",
                    "Content_Length",
                    "Hashtag_Count",
                    "Day_of_Week",
                    "Hour_of_Day",
                ]
                if column in top_posts.columns
            ]
        ].to_dict(orient="records")
        style_context = {
            "top_posts": top_post_context,
            "median_caption_length_characters": int(top_posts["Content_Length"].median()),
            "median_hashtag_count": int(top_posts["Hashtag_Count"].median()),
            "best_observed_posting_times": timing_options,
        }
        prompt = (
            "Create exactly 5 original social media post ideas based on this performance data. "
            "Match the measurable style of the top posts: favor their platforms and post types, "
            "keep captions near the median length, and use a similar number of hashtags. "
            "Do not claim to imitate caption wording because no caption text was provided. "
            "For best_time, choose one of the supplied observed posting times. "
            "Return only a JSON object with this shape: "
            '{"ideas":[{"platform":"...","post_type":"...","caption":"...","best_time":"..."}]}. '
            "Every field must be a non-empty string.\n\n"
            f"Performance data:\n{json.dumps(style_context, ensure_ascii=False)}"
        )

        try:
            with st.spinner("Generating data-informed ideas..."):
                client = Groq(api_key=api_key)
                response = client.chat.completions.create(
                    model="openai/gpt-oss-120b",
                    messages=[
                        {
                            "role": "system",
                            "content": "You create practical social media ideas and follow JSON output requirements exactly.",
                        },
                        {"role": "user", "content": prompt},
                    ],
                    response_format={"type": "json_object"},
                    temperature=0.3,
                )
                result = json.loads(response.choices[0].message.content or "")
                ideas = result.get("ideas") if isinstance(result, dict) else None
                required_fields = ["platform", "post_type", "caption", "best_time"]
                if (
                    not isinstance(ideas, list)
                    or len(ideas) != 5
                    or any(
                        not isinstance(idea, dict)
                        or not all(field in idea for field in required_fields)
                        or any(
                            not isinstance(idea[field], str) or not idea[field].strip()
                            for field in required_fields
                        )
                        for idea in ideas
                    )
                ):
                    raise ValueError("The AI response did not contain exactly 5 complete ideas.")
                st.session_state["post_ideas"] = [
                    {field: idea[field].strip() for field in required_fields}
                    for idea in ideas
                ]
        except APIError as error:
            st.error(f"Groq API error: {error}")
        except (json.JSONDecodeError, ValueError) as error:
            st.error(f"Could not read the generated ideas: {error}")

ideas = st.session_state.get("post_ideas", [])
if ideas:
    st.subheader("Your post ideas")
    ideas_json = json.dumps({"ideas": ideas}, ensure_ascii=False, indent=2)
    st.download_button(
        "Download ideas as JSON",
        data=ideas_json,
        file_name="post_ideas.json",
        mime="application/json",
    )
    with st.expander("View ideas as JSON"):
        st.json({"ideas": ideas})
    for index, idea in enumerate(ideas, start=1):
        with st.container(border=True):
            st.markdown(f"### Idea {index}: {idea['platform']} · {idea['post_type']}")
            st.write(idea["caption"])
            st.caption(f"Best time: {idea['best_time']}")
            escaped_caption = html.escape(idea["caption"], quote=True)
            components.html(
                f"""
                <textarea id="caption-{index}" aria-label="Caption to copy"
                    style="position:absolute;left:-10000px;">{escaped_caption}</textarea>
                <button type="button" onclick="
                    const caption = document.getElementById('caption-{index}');
                    caption.select();
                    if (navigator.clipboard && window.isSecureContext) {{
                        navigator.clipboard.writeText(caption.value);
                    }} else {{
                        document.execCommand('copy');
                    }}
                    this.textContent = 'Copied!';
                ">Copy caption</button>
                """,
                height=44,
            )
