"""
Bug demo: markdown-fenced JSON parsing and unnormalized Day_of_Week values.

Run:  python bug_demo.py
Needs: pandas
"""
import json
import re
import pandas as pd

DAYS_OF_WEEK = [
    "Monday",
    "Tuesday",
    "Wednesday",
    "Thursday",
    "Friday",
    "Saturday",
    "Sunday",
]


def parse_before(raw_text: str):
    """Original logic: direct json.loads without fence stripping."""
    return json.loads(raw_text)


def parse_after(raw_text: str):
    """Fixed logic: extract JSON from markdown fences or braces."""
    cleaned = raw_text.strip()
    fenced = re.search(
        r"```(?:json)?\s*(.*?)\s*```",
        cleaned,
        flags=re.DOTALL | re.IGNORECASE,
    )
    if fenced:
        cleaned = fenced.group(1).strip()
    if not cleaned.startswith("{"):
        start = cleaned.find("{")
        end = cleaned.rfind("}")
        if start != -1 and end != -1 and end > start:
            cleaned = cleaned[start : end + 1]
    return json.loads(cleaned)


def day_chart_before(df: pd.DataFrame) -> pd.Series:
    return (
        df.groupby("Day_of_Week")["Engagement_Rate"]
        .mean()
        .reindex(DAYS_OF_WEEK)
        .dropna()
    )


def day_chart_after(df: pd.DataFrame) -> pd.Series:
    normalized_days = df["Day_of_Week"].astype(str).str.strip().str.title()
    return (
        df.assign(_Day=normalized_days)
        .groupby("_Day")["Engagement_Rate"]
        .mean()
        .reindex(DAYS_OF_WEEK)
        .dropna()
    )


if __name__ == "__main__":
    fenced_payload = (
        "Here are your ideas:\n```json\n"
        '{"ideas":[{"platform":"Instagram","post_type":"Reel","caption":"Test","best_time":"Monday at 6 PM"}]}\n```'
    )

    try:
        parse_before(fenced_payload)
        print("BEFORE parse: unexpectedly succeeded")
    except json.JSONDecodeError as exc:
        print("BEFORE parse failed with JSONDecodeError:", exc)

    parsed = parse_after(fenced_payload)
    print("AFTER parse ideas count:", len(parsed["ideas"]))
    assert len(parsed["ideas"]) == 1

    messy_df = pd.DataFrame(
        {
            "Day_of_Week": [" monday ", "tuesday", "Monday"],
            "Engagement_Rate": [4.0, 5.0, 6.0],
        }
    )
    before_days = day_chart_before(messy_df)
    after_days = day_chart_after(messy_df)

    print("\n=== BEFORE day chart ===")
    print(before_days.to_dict())

    print("\n=== AFTER day chart ===")
    print(after_days.to_dict())

    assert "Monday" in after_days.index
    assert "Tuesday" in after_days.index
    assert round(float(after_days["Monday"]), 2) == 5.0
    print("\nTest passed: fenced JSON parsed and messy day names mapped.")
