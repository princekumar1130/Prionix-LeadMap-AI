def generate_email(
        business_name
):

    subject = (
        f"Website Proposal "
        f"for "
        f"{business_name}"
    )

    body = f"""

Hello,

I came across
{business_name}
while exploring local businesses.

I noticed that your business
could further strengthen its
online presence through a
professional website.

Regards,
Prince Kumar
PrionixAI

"""

    return {

        "subject": subject,

        "body": body

    }