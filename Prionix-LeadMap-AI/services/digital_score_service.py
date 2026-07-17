def calculate_score(
        website,
        rating,
        reviews
):

    score = 0

    if website:
        score += 30

    if rating:

        score += int(
            rating * 10
        )

    if reviews:

        if reviews > 500:
            score += 30

        elif reviews > 100:
            score += 20

        else:
            score += 10

    return min(score, 100)