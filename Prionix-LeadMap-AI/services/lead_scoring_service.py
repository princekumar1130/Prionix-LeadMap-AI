def calculate_lead_score(business):

    score = 100

    if not business.get("websiteUri"):
        score -= 40

    if business.get(
        "userRatingCount",
        0
    ) < 20:

        score -= 20

    if business.get(
        "rating",
        0
    ) < 4:

        score -= 20

    return max(score, 0)