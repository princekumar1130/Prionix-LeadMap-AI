def generate_email(
        business_name
):

    subject = (
        f"Website Proposal for "
        f"{business_name}"
    )

    body = f"""
Hello,

I came across {business_name}
while exploring local businesses.

I noticed that your business could
strengthen its online presence with
a professional website.

Regards,

Prince Kumar
PrionixAI
"""

    return {
        "subject": subject,
        "body": body
    }