import html
import json
import os
from pathlib import Path

import pandas as pd
import streamlit as st
import streamlit.components.v1 as components
from dotenv import load_dotenv
from groq import APIError, Groq


# ---------------------------------------------------------
# 1. APP CONFIGURATION
# ---------------------------------------------------------
st.set_page_config(
    page_title="Social Media Engagement Studio",
    page_icon="📊",
    layout="wide",
)

load_dotenv()

BASE_DIR = Path(__file__).resolve().parent
DATASET_PATH = BASE_DIR / "social_media_engagement_dataset.csv"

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


# ---------------------------------------------------------
# 2. HELPER FUNCTIONS
# ---------------------------------------------------------
def get_groq_api_key():
    """Read the API key from Streamlit Secrets or a local .env file."""
    try:
        secret_key = st.secrets.get("GROQ_API_KEY", "")
    except Exception:
        secret_key = ""

    return secret_key or os.getenv("GROQ_API_KEY", "")


def load_dataset():
    """Load and validate the project CSV dataset."""
    if not DATASET_PATH.exists():
        st.error(
            "Dataset not found. Make sure "
            "'social_media_engagement_dataset.csv' is in the same folder as app.py."
        )
        st.stop()

    try:
        data = pd.read_csv(DATASET_PATH)
    except (OSError, pd.errors.ParserError, UnicodeDecodeError) as error:
        st.error(f"Could not read the dataset: {error}")
        st.stop()

    missing = REQUIRED_COLUMNS.difference(data.columns)
    if missing:
        st.error(
            "The dataset is missing these required columns: "
            + ", ".join(sorted(missing))
        )
        st.stop()

    numeric_columns = [
        "Engagement_Rate",
        "Content_Length",
        "Hashtag_Count",
        "Hour_of_Day",
    ]

    for column in numeric_columns:
        data[column] = pd.to_numeric(data[column], errors="coerce")

    data = data.dropna(
        subset=["Engagement_Rate", "Content_Length", "Hashtag_Count"]
    ).copy()

    if data.empty:
        st.error(
            "The dataset has no usable rows. Check the Engagement_Rate, "
            "Content_Length, and Hashtag_Count columns."
        )
        st.stop()

    # Keep only valid hour values for time-based analysis.
    invalid_hours = ~data["Hour_of_Day"].between(0, 23)
    data.loc[invalid_hours, "Hour_of_Day"] = pd.NA

    return data


def build_ideas_prompt(data):
    """Create a prompt using measurable patterns from the best-performing posts."""
    best_slots = (
        data.dropna(subset=["Hour_of_Day"])
        .groupby(["Day_of_Week", "Hour_of_Day"])["Engagement_Rate"]
        .mean()
        .sort_values(ascending=False)
        .head(5)
    )

    timing_options = [
        f"{day} at {int(hour) % 12 or 12} "
        f"{'AM' if int(hour) < 12 else 'PM'}"
        for day, hour in best_slots.index
    ]

    if not timing_options:
        timing_options = ["Choose a suitable posting time based on your audience"]

    top_posts = data.nlargest(min(10, len(data)), "Engagement_Rate").copy()

    context_columns = [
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

    top_post_context = (
        top_posts[context_columns]
        .astype(object)
        .where(pd.notna(top_posts[context_columns]), None)
        .to_dict(orient="records")
    )

    style_context = {
        "top_posts": top_post_context,
        "median_caption_length_characters": int(
            top_posts["Content_Length"].median()
        ),
        "median_hashtag_count": int(top_posts["Hashtag_Count"].median()),
        "best_observed_posting_times": timing_options,
    }

    prompt = (
        "Create exactly 5 original social media post ideas based on this "
        "performance data. Match the measurable patterns of the top posts: "
        "favor their platforms and post types, keep captions near the median "
        "content length, and use a similar number of hashtags. Do not claim "
        "to imitate existing caption wording because the dataset does not "
        "provide caption text. For best_time, choose one of the supplied "
        "observed posting times. Return only a JSON object with this shape: "
        '{"ideas":[{"platform":"...","post_type":"...","caption":"...",'
        '"best_time":"..."}]}. Every field must be a non-empty string.\n\n'
        f"Performance data:\n{json.dumps(style_context, ensure_ascii=False)}"
    )

    return prompt


def validate_ideas(result):
    """Check that the model returned exactly five complete ideas."""
    if not isinstance(result, dict):
        raise ValueError("The AI response was not a JSON object.")

    ideas = result.get("ideas")
    required_fields = ["platform", "post_type", "caption", "best_time"]

    if not isinstance(ideas, list) or len(ideas) != 5:
        raise ValueError("The AI response did not contain exactly 5 ideas.")

    cleaned_ideas = []

    for idea in ideas:
        if not isinstance(idea, dict):
            raise ValueError("One of the generated ideas has an invalid format.")

        cleaned_idea = {}

        for field in required_fields:
            value = idea.get(field)

            if not isinstance(value, str) or not value.strip():
                raise ValueError(
                    f"An idea is missing a valid '{field}' value."
                )

            cleaned_idea[field] = value.strip()

        cleaned_ideas.append(cleaned_idea)

    return cleaned_ideas


# ---------------------------------------------------------
# 3. PAGE HEADER
# ---------------------------------------------------------
st.title("📊 Social Media Engagement Studio")
st.caption(
    "Explore what works, understand engagement patterns, "
    "and create data-informed social media post ideas."
)

st.divider()


# ---------------------------------------------------------
# 4. LOAD DATASET
# ---------------------------------------------------------
df = load_dataset()

top_posts = df.nlargest(min(10, len(df)), "Engagement_Rate").copy()

caption_column = next(
    (
        column
        for column in df.columns
        if column.lower() in {"caption", "content", "post_text"}
    ),
    None,
)


# ---------------------------------------------------------
# 5. ENGAGEMENT OVERVIEW
# ---------------------------------------------------------
st.subheader("📈 Engagement Overview")

metric_columns = st.columns(4)

metric_columns[0].metric("Posts analyzed", f"{len(df):,}")
metric_columns[1].metric(
    "Average engagement rate",
    f"{df['Engagement_Rate'].mean():.2f}%",
)
metric_columns[2].metric(
    "Top post rate",
    f"{top_posts['Engagement_Rate'].max():.2f}%",
)
metric_columns[3].metric("Platforms", str(df["Platform"].nunique()))

st.divider()


# ---------------------------------------------------------
# 6. ENGAGEMENT CHARTS
# ---------------------------------------------------------
st.subheader("📊 Engagement Patterns")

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
    by_day = (
        df.groupby("Day_of_Week")["Engagement_Rate"]
        .mean()
        .reindex(DAYS_OF_WEEK)
        .dropna()
    )
    st.bar_chart(by_day.rename("Average engagement rate (%)"))

with chart_columns[2]:
    st.markdown("**Average engagement by hour**")
    by_hour = (
        df.dropna(subset=["Hour_of_Day"])
        .groupby("Hour_of_Day")["Engagement_Rate"]
        .mean()
        .reindex(range(24))
        .dropna()
    )
    st.bar_chart(by_hour.rename("Average engagement rate (%)"))

st.divider()


# ---------------------------------------------------------
# 7. TOP POSTS AND CAPTION PATTERNS
# ---------------------------------------------------------
st.subheader("🏆 Top 10 Posts and Caption Patterns")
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
    questions = (
        top_posts[caption_column]
        .fillna("")
        .astype(str)
        .str.contains(r"\?", regex=True)
    )
    st.info(
        f"{int(questions.sum())} of the top {len(top_posts)} captions contain a question."
    )
else:
    st.info(
        "The supplied dataset has no caption-text column. Length and hashtag "
        "patterns are available, but question usage cannot be measured."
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

st.divider()


# ---------------------------------------------------------
# 8. GENERATE AI POST IDEAS
# ---------------------------------------------------------
st.subheader("✨ Generate 5 Social Media Post Ideas")
st.caption(
    "Ideas are based on the top posts' platform, format, length, hashtag, "
    "and timing patterns. The dataset does not include actual captions, "
    "so the AI uses measurable patterns rather than copying caption examples."
)

if st.button("🚀 Generate Ideas", type="primary"):
    api_key = get_groq_api_key()

    if not api_key:
        st.error(
            "GROQ_API_KEY was not found. Add it to Streamlit Cloud Secrets "
            "or to your local .env file."
        )
    else:
        try:
            prompt = build_ideas_prompt(df)

            with st.spinner("Generating data-informed post ideas..."):
                client = Groq(api_key=api_key)

                response = client.chat.completions.create(
                    model="openai/gpt-oss-120b",
                    messages=[
                        {
                            "role": "system",
                            "content": (
                                "You create practical social media ideas. "
                                "Follow the requested JSON format exactly."
                            ),
                        },
                        {"role": "user", "content": prompt},
                    ],
                    response_format={"type": "json_object"},
                    temperature=0.3,
                )

                response_text = response.choices[0].message.content or ""
                result = json.loads(response_text)
                st.session_state["post_ideas"] = validate_ideas(result)

        except APIError as error:
            st.error(f"Groq API error: {error}")
        except json.JSONDecodeError:
            st.error(
                "The AI returned a response that was not valid JSON. "
                "Please click Generate Ideas again."
            )
        except ValueError as error:
            st.error(f"Could not validate the generated ideas: {error}")
        except Exception as error:
            st.error(
                "An unexpected error occurred while generating ideas. "
                f"Details: {error}"
            )


# ---------------------------------------------------------
# 9. DISPLAY AND DOWNLOAD GENERATED IDEAS
# ---------------------------------------------------------
ideas = st.session_state.get("post_ideas", [])

if ideas:
    st.divider()
    st.subheader("💡 Your Generated Post Ideas")

    ideas_json = json.dumps(
        {"ideas": ideas},
        ensure_ascii=False,
        indent=2,
    )

    st.download_button(
        "⬇️ Download Ideas as JSON",
        data=ideas_json,
        file_name="post_ideas.json",
        mime="application/json",
    )

    with st.expander("View ideas as JSON"):
        st.json({"ideas": ideas})

    for index, idea in enumerate(ideas, start=1):
        with st.container(border=True):
            st.markdown(
                f"### Idea {index}: {idea['platform']} · {idea['post_type']}"
            )
            st.write(idea["caption"])
            st.caption(f"🕒 Best time: {idea['best_time']}")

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

st.divider()
st.caption("Social Media Engagement Studio · Powered by Streamlit and Groq AI")
