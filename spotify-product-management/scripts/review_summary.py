from pathlib import Path
from collections import Counter
import json

import pandas as pd

# ============================================================
# Configuration
# ============================================================

INPUT = Path("data/processed/scored_reviews.csv")

REPORT_DIR = Path("reports")
REPORT_DIR.mkdir(exist_ok=True)

SUMMARY_JSON = REPORT_DIR / "summary.json"
PRESENTATION_MD = REPORT_DIR / "presentation_data.md"

TOP_TERMS = 15
TOP_REVIEWS = 10

# ============================================================
# Load Data
# ============================================================

def load_reviews():

    df = pd.read_csv(INPUT)

    discovery_df = df[df["selected_for_gpt"] == True].copy()

    return df, discovery_df


# ============================================================
# Helper Functions
# ============================================================

def explode_counter(series):

    counter = Counter()

    for value in series.dropna():

        if not str(value).strip():
            continue

        items = [
            x.strip()
            for x in str(value).split(",")
            if x.strip()
        ]

        counter.update(items)

    return counter


def feature_mentions(term_counter):

    spotify_features = [

        "discover weekly",
        "smart shuffle",
        "daily mix",
        "release radar",
        "ai dj",
        "blend",
        "radio",
        "playlist",

    ]

    features = {}

    for feature in spotify_features:

        if feature in term_counter:

            features[feature] = term_counter[feature]

    return dict(
        sorted(
            features.items(),
            key=lambda x: x[1],
            reverse=True
        )
    )


# ============================================================
# Dataset Summary
# ============================================================

def dataset_summary(df, discovery_df):

    return {

        "total_reviews": len(df),

        "discovery_reviews": len(discovery_df),

        "discovery_percentage": round(
            len(discovery_df) * 100 / len(df),
            2
        ),

        "average_rating": round(
            discovery_df["rating"].mean(),
            2
        ),

        "average_discovery_score": round(
            discovery_df["discovery_score"].mean(),
            2
        ),

        "average_priority_score": round(
            discovery_df["priority_score"].mean(),
            2
        )

    }


# ============================================================
# Ratings
# ============================================================

def rating_summary(discovery_df):

    return (
        discovery_df["rating"]
        .value_counts()
        .sort_index()
        .to_dict()
    )


# ============================================================
# Countries
# ============================================================

def country_summary(discovery_df):

    return (
        discovery_df["country"]
        .value_counts()
        .to_dict()
    )


# ============================================================
# Categories
# ============================================================

def category_summary(discovery_df):

    counter = explode_counter(
        discovery_df["categories"]
    )

    return dict(
        counter.most_common(10)
    )


# ============================================================
# Terms
# ============================================================

def term_summary(discovery_df):

    counter = explode_counter(
        discovery_df["matched_terms"]
    )

    return dict(
        counter.most_common(TOP_TERMS)
    )


# ============================================================
# Feature Summary
# ============================================================

def spotify_feature_summary(discovery_df):

    counter = explode_counter(
        discovery_df["matched_terms"]
    )

    return feature_mentions(counter)


# ============================================================
# Top Reviews
# ============================================================

def top_reviews(discovery_df):

    columns = [

        "original_review_id",

        "priority_score",

        "rating",

        "country",

        "matched_terms",

        "review"

    ]

    top = (
        discovery_df
        .sort_values(
            "priority_score",
            ascending=False
        )
        .head(TOP_REVIEWS)
    )

    return top[columns].to_dict(
        orient="records"
    )

# ============================================================
# JSON Report
# ============================================================

def generate_summary_json(df, discovery_df):

    summary = {

        "dataset": dataset_summary(df, discovery_df),

        "ratings": rating_summary(discovery_df),

        "countries": country_summary(discovery_df),

        "categories": category_summary(discovery_df),

        "spotify_features": spotify_feature_summary(discovery_df),

        "top_terms": term_summary(discovery_df),

        "top_reviews": top_reviews(discovery_df)

    }

    with open(
        SUMMARY_JSON,
        "w",
        encoding="utf-8"
    ) as f:

        json.dump(
            summary,
            f,
            indent=4,
            ensure_ascii=False
        )

    return summary


# ============================================================
# Markdown Report
# ============================================================

def generate_markdown(summary):

    dataset = summary["dataset"]

    md = []

    md.append("# Spotify Voice of Customer Summary\n")

    md.append("## Dataset\n")

    md.append(f"- Total reviews analysed: **{dataset['total_reviews']}**")
    md.append(f"- Discovery reviews selected: **{dataset['discovery_reviews']}**")
    md.append(f"- Discovery coverage: **{dataset['discovery_percentage']}%**")
    md.append(f"- Average rating: **{dataset['average_rating']}**")
    md.append("")

    md.append("## Top Discovery Categories\n")

    for category, count in summary["categories"].items():
        md.append(f"- {category.title()}: {count}")

    md.append("")

    md.append("## Most Mentioned Spotify Features\n")

    for feature, count in summary["spotify_features"].items():
        md.append(f"- {feature.title()} ({count})")

    md.append("")

    md.append("## Most Common Discovery Terms\n")

    for term, count in summary["top_terms"].items():
        md.append(f"- {term} ({count})")

    md.append("")

    md.append("## Initial Observations\n")

    md.append("- Discovery discussions are concentrated around Spotify recommendation features.")
    md.append("- Discover Weekly, Smart Shuffle and Daily Mix dominate user conversations.")
    md.append("- Lower-rated reviews frequently mention repetitive recommendations and lack of variety.")
    md.append("- Higher-rated reviews often praise successful music discovery experiences.")
    md.append("- This dataset will be used for AI-based thematic analysis in the next stage.")

    with open(
        PRESENTATION_MD,
        "w",
        encoding="utf-8"
    ) as f:

        f.write("\n".join(md))


# ============================================================
# Console Summary
# ============================================================

def print_summary(summary):

    dataset = summary["dataset"]

    print("=" * 65)
    print("Spotify Voice of Customer Summary")
    print("=" * 65)

    print("\nDATASET")
    print("-" * 65)
    print(f"Total Reviews              : {dataset['total_reviews']}")
    print(f"Discovery Reviews          : {dataset['discovery_reviews']}")
    print(f"Discovery Coverage         : {dataset['discovery_percentage']}%")
    print(f"Average Rating             : {dataset['average_rating']}")
    print(f"Average Discovery Score    : {dataset['average_discovery_score']}")
    print(f"Average Priority Score     : {dataset['average_priority_score']}")

    print("\nTOP CATEGORIES")
    print("-" * 65)

    for category, count in summary["categories"].items():
        print(f"{category:<25} {count}")

    print("\nSPOTIFY FEATURES")
    print("-" * 65)

    for feature, count in summary["spotify_features"].items():
        print(f"{feature:<25} {count}")

    print("\nTOP DISCOVERY TERMS")
    print("-" * 65)

    for term, count in summary["top_terms"].items():
        print(f"{term:<25} {count}")

    print("\nCOUNTRIES")
    print("-" * 65)

    for country, count in summary["countries"].items():
        print(f"{country:<10} {count}")

    print("\nTOP PRIORITY REVIEWS")
    print("-" * 65)

    for review in summary["top_reviews"]:

        print(
            f"ID:{review['original_review_id']:>4} "
            f" Score:{review['priority_score']:>3} "
            f" Rating:{review['rating']}⭐"
        )

    print("\nReports Generated")
    print("-" * 65)
    print(f"JSON     : {SUMMARY_JSON}")
    print(f"Markdown : {PRESENTATION_MD}")

    print("=" * 65)


# ============================================================
# Main
# ============================================================

def main():

    df, discovery_df = load_reviews()

    summary = generate_summary_json(
        df,
        discovery_df
    )

    generate_markdown(summary)

    print_summary(summary)


if __name__ == "__main__":
    main()
