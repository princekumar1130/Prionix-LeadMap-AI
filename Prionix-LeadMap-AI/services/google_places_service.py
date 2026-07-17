import requests
from flask import current_app

def search_businesses(location, category):

    api_key = current_app.config[
        "GOOGLE_API_KEY"
    ]

    query = f"{category} in {location}"

    print("API:", api_key)
    print("QUERY:", query)

    url = (
        "https://places.googleapis.com/v1/places:searchText"
    )

    headers = {

        "Content-Type":
        "application/json",

        "X-Goog-Api-Key":
        api_key,

        "X-Goog-FieldMask":
        (
            "places.id,"
            "places.displayName,"
            "places.formattedAddress,"
            "places.rating,"
            "places.userRatingCount,"
            "places.websiteUri,"
            "places.googleMapsUri,"
            "places.primaryType"     
        )
    }

    payload = {
        "textQuery": query
    }

    response = requests.post(
        url,
        headers=headers,
        json=payload
    )

    data = response.json()

    print(data)

    return data.get(
        "places",
        []
    )

def get_business_details(place_id):

    api_key = current_app.config[
        "GOOGLE_API_KEY"
    ]

    url = (
        f"https://places.googleapis.com/v1/places/{place_id}"
    )

    headers = {

        "X-Goog-Api-Key":
        api_key,

        "X-Goog-FieldMask":
        (
            "displayName,"
            "formattedAddress,"
            "rating,"
            "websiteUri,"
            "googleMapsUri,"
            "nationalPhoneNumber"
        )
    }

    response = requests.get(
        url,
        headers=headers
    )

    data = response.json()

    print(data)

    return data