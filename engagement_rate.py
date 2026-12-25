"""Creator engagement-rate analysis.

Median interactions are used instead of the average so one viral post
does not distort what a typical post delivers.
"""
from statistics import median

def engagement_rate(posts, followers):
    """posts: list of dicts with public likes/comments. Hidden likes are excluded."""
    interactions = [p["likes"] + p["comments"] for p in posts if p.get("likes") is not None]
    if not interactions or not followers:
        return None
    med = median(interactions)
    return {
        "posts_analyzed": len(interactions),
        "median_interactions": med,
        "median_er_pct": round(med / followers * 100, 2),
        "average_interactions": round(sum(interactions) / len(interactions), 1),
    }

if __name__ == "__main__":
    sample = [{"likes": 980, "comments": 44}, {"likes": 1210, "comments": 61},
              {"likes": 30481, "comments": 136}, {"likes": None, "comments": 30}]
    print(engagement_rate(sample, followers=26535))
