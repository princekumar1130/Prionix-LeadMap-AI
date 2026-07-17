from flask import Blueprint, render_template
from database.models import Business

dashboard_bp = Blueprint(
    "dashboard",
    __name__
)


@dashboard_bp.route("/")
def dashboard():

    total = Business.query.count()

    no_website = Business.query.filter(
        Business.website == None
    ).count()

    return render_template(
        "dashboard.html",
        total=total,
        no_website=no_website
    )