from database.db import db


class Business(db.Model):

    id = db.Column(
        db.Integer,
        primary_key=True
    )

    place_id = db.Column(
        db.String(200)
    )

    name = db.Column(
        db.String(300)
    )

    category = db.Column(
        db.String(200)
    )

    rating = db.Column(
        db.Float
    )

    reviews = db.Column(
        db.Integer
    )

    phone = db.Column(
        db.String(100)
    )

    email = db.Column(
        db.String(200)
    )

    website = db.Column(
        db.String(300)
    )

    address = db.Column(
        db.Text
    )

    maps_link = db.Column(
        db.Text
    )

    digital_score = db.Column(
        db.Integer
    )

    ai_summary = db.Column(
        db.Text
    )

    whatsapp_message = db.Column(
        db.Text
    )


class SavedLead(db.Model):

    id = db.Column(
        db.Integer,
        primary_key=True
    )

    business_name = db.Column(
        db.String(200)
    )

    priority = db.Column(
        db.String(50)
    )

    notes = db.Column(
        db.Text
    )

    status = db.Column(
        db.String(100)
    )