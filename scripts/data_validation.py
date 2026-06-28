"""
Data Validation Script for Twitter Engagement Analytics Dashboard
================================================================

This script performs a comprehensive set of data quality checks on the
raw Twitter engagement CSV dataset. Each check is reported as PASS or FAIL
with supporting details. A full report is also saved to a text file.

Checks performed:
  1. Null values in every column
  2. Duplicate Tweet_IDs
  3. Engagement arithmetic: Likes + Retweets + Replies == Engagements
  4. Engagement_Rate formula: Engagements / Impressions * 100
  5. Media columns zero when Has_Media is False
  6. URL_Clicks zero when Has_Link is False
  7. Hashtag_Clicks zero when Has_Hashtag is False
  8. No negative values in numeric columns
  9. All dates within the year 2020

Author: Auto-generated validation script
"""

import os
import sys
import pandas as pd

# ---------------------------------------------------------------------------
# Configuration
# ---------------------------------------------------------------------------

# Paths are relative to the project root directory
PROJECT_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA_PATH = os.path.join(PROJECT_ROOT, "data", "raw", "twitter_engagement_data.csv")
REPORT_PATH = os.path.join(PROJECT_ROOT, "data", "processed", "validation_report.txt")

# Tolerance for floating-point comparisons (e.g., rounding differences)
TOLERANCE = 0.5  # allows up to ±0.5 difference for engagement sums
RATE_TOLERANCE = 0.5  # allows up to ±0.5 percentage-point difference for rates

# Numeric columns that should never contain negative values
NUMERIC_COLUMNS = [
    "Likes", "Retweets", "Replies", "Impressions", "Engagements",
    "Engagement_Rate", "Media_Views", "Media_Engagements", "URL_Clicks",
    "Profile_Clicks", "Hashtag_Clicks", "App_Opens", "Word_Count",
    "Character_Count"
]


def print_header(title: str) -> None:
    """Print a visually separated section header."""
    print(f"\n{'=' * 70}")
    print(f"  {title}")
    print(f"{'=' * 70}")


def report_result(check_name: str, passed: bool, details: str = "") -> str:
    """
    Print a PASS/FAIL result to the console and return a formatted string
    for the report file.

    Parameters
    ----------
    check_name : str
        A short label describing the check.
    passed : bool
        True if the check passed, False otherwise.
    details : str
        Additional context (e.g., counts of failing rows).

    Returns
    -------
    str
        A formatted line for the report file.
    """
    status = "PASS" if passed else "FAIL"
    line = f"  [{status}] {check_name}"
    if details:
        line += f"  --  {details}"
    print(line)
    return line


# ===========================================================================
# Main validation routine
# ===========================================================================

def main() -> None:
    """Run all validation checks and write the report."""

    # We'll accumulate report lines in a list so we can write them all at
    # the end to the report file.
    report_lines: list[str] = []

    # ------------------------------------------------------------------
    # 0. Load the dataset
    # ------------------------------------------------------------------
    print_header("Loading Dataset")

    if not os.path.isfile(DATA_PATH):
        msg = f"ERROR: Data file not found at {DATA_PATH}"
        print(msg)
        sys.exit(1)

    df = pd.read_csv(DATA_PATH)
    print(f"  Loaded {len(df):,} rows and {len(df.columns)} columns from:")
    print(f"    {DATA_PATH}")
    report_lines.append(f"Dataset: {DATA_PATH}")
    report_lines.append(f"Rows: {len(df):,}  |  Columns: {len(df.columns)}")
    report_lines.append("")

    # ------------------------------------------------------------------
    # CHECK 1: Null values per column
    # ------------------------------------------------------------------
    print_header("Check 1 — Null Values")
    null_counts = df.isnull().sum()
    total_nulls = null_counts.sum()
    # Only report columns that actually have nulls
    null_detail = ", ".join(
        f"{col} ({null_counts[col]})" for col in null_counts.index if null_counts[col] > 0
    ) or "None"
    check1_passed = total_nulls == 0
    report_lines.append(
        report_result("Null values", check1_passed,
                      f"Total nulls: {total_nulls}  |  {null_detail}")
    )
    report_lines.append("")

    # ------------------------------------------------------------------
    # CHECK 2: Duplicate Tweet_IDs
    # ------------------------------------------------------------------
    print_header("Check 2 — Duplicate Tweet_IDs")
    total_ids = len(df["Tweet_ID"])
    unique_ids = df["Tweet_ID"].nunique()
    dup_count = total_ids - unique_ids
    check2_passed = dup_count == 0
    report_lines.append(
        report_result("Duplicate Tweet_IDs", check2_passed,
                      f"Total: {total_ids}  |  Unique: {unique_ids}  |  Duplicates: {dup_count}")
    )
    report_lines.append("")

    # ------------------------------------------------------------------
    # CHECK 3: Likes + Retweets + Replies == Engagements
    # ------------------------------------------------------------------
    print_header("Check 3 — Engagement Arithmetic (Likes+Retweets+Replies == Engagements)")
    expected_engagements = df["Likes"] + df["Retweets"] + df["Replies"]
    diff = (df["Engagements"] - expected_engagements).abs()
    # Rows where the difference exceeds our tolerance
    failing_rows = df[diff > TOLERANCE]
    check3_passed = len(failing_rows) == 0
    detail = (f"Failing rows: {len(failing_rows)}  "
              f"(tolerance ±{TOLERANCE})")
    if not check3_passed:
        # Show a few example discrepancies for debugging
        examples = failing_rows.head(3)[["Tweet_ID", "Likes", "Retweets", "Replies", "Engagements"]]
        detail += f"\n         Examples:\n{examples.to_string(index=False)}"
    report_lines.append(report_result("Engagement sum", check3_passed, detail))
    report_lines.append("")

    # ------------------------------------------------------------------
    # CHECK 4: Engagement_Rate == Engagements / Impressions * 100
    # ------------------------------------------------------------------
    print_header("Check 4 — Engagement_Rate Formula")
    # Avoid division by zero — only check rows where Impressions > 0
    mask = df["Impressions"] > 0
    expected_rate = (df.loc[mask, "Engagements"] / df.loc[mask, "Impressions"]) * 100
    rate_diff = (df.loc[mask, "Engagement_Rate"] - expected_rate).abs()
    failing_rate_rows = df.loc[mask][rate_diff > RATE_TOLERANCE]
    check4_passed = len(failing_rate_rows) == 0
    detail = (f"Failing rows: {len(failing_rate_rows)}  "
              f"(tolerance ±{RATE_TOLERANCE} pp)")
    if not check4_passed:
        examples = failing_rate_rows.head(3)[["Tweet_ID", "Engagements", "Impressions", "Engagement_Rate"]]
        detail += f"\n         Examples:\n{examples.to_string(index=False)}"
    report_lines.append(report_result("Engagement rate formula", check4_passed, detail))
    report_lines.append("")

    # ------------------------------------------------------------------
    # CHECK 5: Media columns zero when Has_Media is False
    # ------------------------------------------------------------------
    print_header("Check 5 — Media Columns When Has_Media is False")
    no_media = df[df["Has_Media"] == False]  # noqa: E712 — pandas comparison
    media_violations_views = (no_media["Media_Views"] != 0).sum()
    media_violations_eng = (no_media["Media_Engagements"] != 0).sum()
    total_media_violations = media_violations_views + media_violations_eng
    check5_passed = total_media_violations == 0
    detail = (f"Rows without media: {len(no_media)}  |  "
              f"Non-zero Media_Views: {media_violations_views}  |  "
              f"Non-zero Media_Engagements: {media_violations_eng}")
    report_lines.append(report_result("Media columns zero check", check5_passed, detail))
    report_lines.append("")

    # ------------------------------------------------------------------
    # CHECK 6: URL_Clicks zero when Has_Link is False
    # ------------------------------------------------------------------
    print_header("Check 6 — URL_Clicks When Has_Link is False")
    no_link = df[df["Has_Link"] == False]  # noqa: E712
    url_violations = (no_link["URL_Clicks"] != 0).sum()
    check6_passed = url_violations == 0
    detail = (f"Rows without link: {len(no_link)}  |  "
              f"Non-zero URL_Clicks: {url_violations}")
    report_lines.append(report_result("URL_Clicks zero check", check6_passed, detail))
    report_lines.append("")

    # ------------------------------------------------------------------
    # CHECK 7: Hashtag_Clicks zero when Has_Hashtag is False
    # ------------------------------------------------------------------
    print_header("Check 7 — Hashtag_Clicks When Has_Hashtag is False")
    no_hashtag = df[df["Has_Hashtag"] == False]  # noqa: E712
    hashtag_violations = (no_hashtag["Hashtag_Clicks"] != 0).sum()
    check7_passed = hashtag_violations == 0
    detail = (f"Rows without hashtag: {len(no_hashtag)}  |  "
              f"Non-zero Hashtag_Clicks: {hashtag_violations}")
    report_lines.append(report_result("Hashtag_Clicks zero check", check7_passed, detail))
    report_lines.append("")

    # ------------------------------------------------------------------
    # CHECK 8: No negative values in numeric columns
    # ------------------------------------------------------------------
    print_header("Check 8 — Negative Values in Numeric Columns")
    negative_details = {}
    for col in NUMERIC_COLUMNS:
        neg_count = (df[col] < 0).sum()
        if neg_count > 0:
            negative_details[col] = neg_count
    total_negatives = sum(negative_details.values())
    check8_passed = total_negatives == 0
    neg_detail = ", ".join(f"{col}: {cnt}" for col, cnt in negative_details.items())
    detail = f"Total negative values: {total_negatives}"
    if neg_detail:
        detail += f"  |  {neg_detail}"
    report_lines.append(report_result("No negative values", check8_passed, detail))
    report_lines.append("")

    # ------------------------------------------------------------------
    # CHECK 9: All dates within the year 2020
    # ------------------------------------------------------------------
    print_header("Check 9 — Dates Within Year 2020")
    df["Tweet_Date_parsed"] = pd.to_datetime(df["Tweet_Date"], errors="coerce")
    out_of_range = df[
        (df["Tweet_Date_parsed"].dt.year != 2020) | df["Tweet_Date_parsed"].isna()
    ]
    check9_passed = len(out_of_range) == 0
    detail = f"Out-of-range or invalid dates: {len(out_of_range)}"
    if not check9_passed:
        # Show the unique years found (excluding NaT)
        valid_dates = df.dropna(subset=["Tweet_Date_parsed"])
        unique_years = sorted(valid_dates["Tweet_Date_parsed"].dt.year.unique())
        detail += f"  |  Years found: {unique_years}"
    report_lines.append(report_result("Dates in 2020", check9_passed, detail))
    report_lines.append("")

    # ------------------------------------------------------------------
    # Summary
    # ------------------------------------------------------------------
    print_header("Validation Summary")

    all_checks = {
        "Check 1: Null values": check1_passed,
        "Check 2: Duplicate Tweet_IDs": check2_passed,
        "Check 3: Engagement arithmetic": check3_passed,
        "Check 4: Engagement_Rate formula": check4_passed,
        "Check 5: Media columns consistency": check5_passed,
        "Check 6: URL_Clicks consistency": check6_passed,
        "Check 7: Hashtag_Clicks consistency": check7_passed,
        "Check 8: No negative values": check8_passed,
        "Check 9: Dates within 2020": check9_passed,
    }

    passed = sum(1 for v in all_checks.values() if v)
    failed = sum(1 for v in all_checks.values() if not v)

    for name, result in all_checks.items():
        status = "PASS" if result else "FAIL"
        print(f"  [{status}] {name}")

    print(f"\n  Total: {passed} PASSED, {failed} FAILED out of {len(all_checks)} checks")

    # Write summary to report
    report_lines.append("=" * 70)
    report_lines.append("VALIDATION SUMMARY")
    report_lines.append("=" * 70)
    for name, result in all_checks.items():
        status = "PASS" if result else "FAIL"
        report_lines.append(f"  [{status}] {name}")
    report_lines.append(f"\n  Total: {passed} PASSED, {failed} FAILED out of {len(all_checks)} checks")
    report_lines.append("")

    # ------------------------------------------------------------------
    # Save the report to disk
    # ------------------------------------------------------------------
    os.makedirs(os.path.dirname(REPORT_PATH), exist_ok=True)
    with open(REPORT_PATH, "w", encoding="utf-8") as f:
        f.write("\n".join(report_lines))
    print(f"\n  Report saved to: {REPORT_PATH}")


# ===========================================================================
# Entry point
# ===========================================================================
if __name__ == "__main__":
    main()