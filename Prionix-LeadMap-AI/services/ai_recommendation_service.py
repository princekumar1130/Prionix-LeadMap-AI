def get_ai_recommendation(business):

    recommendations = []

    if not business.get(
            "websiteUri"
    ):

        recommendations.append(
            "No website found."
        )

    if business.get(
            "userRatingCount",
            0
    ) > 100:

        recommendations.append(
            "High popularity."
        )

    if business.get(
            "rating",
            0
    ) > 4.5:

        recommendations.append(
            "Strong customer trust."
        )

    return recommendations