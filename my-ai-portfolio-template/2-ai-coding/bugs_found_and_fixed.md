# Bugs Found and Fixed

**Project:** Social Media Engagement Studio (`4-mini-project/`)

I found and fixed **two bugs** in `app.py`. Both fixes are demonstrated and verified in `bug_demo.py`.

---

## Bug 1: Markdown-wrapped JSON responses cause avoidable `JSONDecodeError` failures

### Problem
When generating ideas in `app.py`, the code passed `response_text` directly to `json.loads(response_text)`. If the AI model wraps the JSON payload in ```` ```json ... ``` ```` code fences or adds brief text around the JSON object, `json.loads()` fails even when the JSON inside is valid.

### Cause
`json.loads()` expects raw JSON at the top level and does not strip markdown fences or locate the outermost `{...}` block.

```python
# Original code (buggy)
response_text = response.choices[0].message.content or ""
result = json.loads(response_text)
```

### Fix
Added a `parse_ideas_json()` helper in `app.py` that strips markdown code fences and extracts the outer `{` ... `}` JSON object before calling `json.loads()`:

```python
def parse_ideas_json(raw_text: str) -> dict:
    """Parse JSON from model output even if wrapped in markdown fences or text."""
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
```

---

## Bug 2: Unnormalized `Day_of_Week` values get dropped in the day-of-week chart

### Problem
In `app.py`, the engagement-by-day chart grouped by `Day_of_Week` and called `.reindex(DAYS_OF_WEEK).dropna()`. If a CSV contained `" monday "` or `"tuesday"`, it did not match `"Monday"` or `"Tuesday"` in `DAYS_OF_WEEK`, causing those rows to vanish from the chart.

### Cause
`Day_of_Week` strings were not trimmed or title-cased before grouping and reindexing.

```python
# Original code (buggy)
by_day = (
    df.groupby("Day_of_Week")["Engagement_Rate"]
    .mean()
    .reindex(DAYS_OF_WEEK)
    .dropna()
)
```

### Fix
Normalized `Day_of_Week` by stripping extra whitespace and title-casing weekday names before grouping:

```python
normalized_days = df["Day_of_Week"].astype(str).str.strip().str.title()
by_day = (
    df.assign(_Normalized_Day=normalized_days)
    .groupby("_Normalized_Day")["Engagement_Rate"]
    .mean()
    .reindex(DAYS_OF_WEEK)
    .dropna()
)
```

---

## Summary

| | Bug 1: fenced JSON | Bug 2: unnormalized days |
|---|---|---|
| Symptom | Valid fenced JSON triggers parse error | Padded/lowercase days vanish from chart |
| Fixed in | `app.py` (`parse_ideas_json`) | `app.py` (day-of-week chart) |
| Test | `bug_demo.py` | `bug_demo.py` |

## Test

Run the demo script to verify both fixes:

```bash
python bug_demo.py
```

It prints `BEFORE (buggy)` and `AFTER (fixed)` output for both cases and ends with:

```text
All tests passed: fenced JSON parsed and messy day names mapped.
```

## Lessons learned
- Always sanitize and normalize string categories before reindexing against a fixed label list.
- Guarding JSON parsing against markdown wrappers makes LLM integrations more resilient.
- Writing a small standalone script lets you prove a bug exists and verify the fix without needing a live API call.