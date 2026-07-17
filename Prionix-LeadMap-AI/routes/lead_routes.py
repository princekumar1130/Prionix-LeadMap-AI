from flask import Blueprint, render_template

lead_bp = Blueprint(
    "lead",
    __name__
)


@lead_bp.route("/saved-leads")
def saved_leads():

    return render_template(
        "saved_leads.html"
    )