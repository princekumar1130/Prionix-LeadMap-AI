from flask import (
    Blueprint,
    render_template,
    request
)

from services.google_places_service import (
    search_businesses,
    get_business_details
)

from services.digital_score_service import (
    calculate_score
)



from services.whatsapp_service import (
    generate_message
)

from services.email_service import (
    generate_email
)

business_bp = Blueprint(
    "business",
    __name__
)
from services.lead_scoring_service import (
    calculate_lead_score
)

from services.ai_recommendation_service import (
    get_ai_recommendation
)


@business_bp.route(
    "/search",
    methods=["GET", "POST"]
)
def search():

    if request.method == "GET":
        return render_template(
            "dashboard.html"
        )

    city = request.form.get("city")
    category = request.form.get("category")

    businesses = search_businesses(
        city,
        category
    )

    for business in businesses:

        # Get extra details
        details = get_business_details(
            business["id"]
        )

        business["phone"] = details.get(
            "nationalPhoneNumber"
        )

        business["lead_score"] = (
            calculate_lead_score(
                business
            )
        )

        business["recommendation"] = (
            get_ai_recommendation(
                business
            )
        )

        business["has_website"] = bool(
            business.get(
                "websiteUri"
            )
        )

    return render_template(
        "search.html",
        businesses=businesses
    )
    


@business_bp.route(
    "/business/<place_id>"
)
def business_detail(place_id):

    details = get_business_details(
        place_id
    )

    result = details.get(
        "result",
        {}
    )

    score = calculate_score(
        result.get("website"),
        result.get("rating"),
        result.get("user_ratings_total")
    )

    ai_text = get_ai_recommendation(
    result
)

    whatsapp = generate_message(
        result.get("name")
    )

    email = generate_email(
        result.get("name")
    )

    return render_template(
        "business_details.html",
        business=result,
        score=score,
        ai_text=ai_text,
        whatsapp=whatsapp,
        email=email
    )
