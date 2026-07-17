def analyze_business(data):

    result = {}

    result["has_website"] = bool(
        data.get("website")
    )

    result["rating"] = data.get(
        "rating",
        0
    )

    result["reviews"] = data.get(
        "user_ratings_total",
        0
    )

    return result