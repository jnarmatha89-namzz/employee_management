
import os
import requests
from html import escape
from dotenv import load_dotenv

load_dotenv()


def send_welcome_email(receiver_email, hr_name):

    api_key = os.getenv("BREVO_API_KEY")
    sender_email = os.getenv("BREVO_SENDER_EMAIL")
    sender_name = os.getenv(
        "BREVO_SENDER_NAME",
        "AKTWINS HR Management"
    )

    if not api_key or not sender_email:
        print("Brevo configuration missing")
        return False

    url = "https://api.brevo.com/v3/smtp/email"

    headers = {
        "accept": "application/json",
        "api-key": api_key,
        "content-type": "application/json"
    }

    safe_name = escape(str(hr_name))

    payload = {
        "sender": {
            "name": sender_name,
            "email": sender_email
        },
        "to": [
            {
                "email": receiver_email,
                "name": hr_name
            }
        ],
        "subject": "Welcome to AKTWINS HR Management System!",
        "htmlContent": f"""
        <!DOCTYPE html>
        <html>
        <body style="font-family:Arial,sans-serif;
                     background:#f4f6fa;padding:30px;">

          <div style="max-width:550px;margin:auto;
                      background:white;padding:30px;
                      border-radius:12px;">

            <h2 style="color:#173b65;">
                Welcome to AKTWINS!
            </h2>

            <p>Dear <b>{safe_name}</b>,</p>

            <p>
                Your HR account has been successfully
                created.
            </p>

            <p>
                You can now log in to the AKTWINS HR
                Management System and manage employee
                information, attendance, salary details
                and other HR activities.
            </p>

            <p>We are happy to have you with us!</p>

            <br>

            <p>
                Best Regards,<br>
                <b>AKTWINS HR Management Team</b>
            </p>

          </div>
        </body>
        </html>
        """,
        "textContent": (
            f"Dear {hr_name},\n\n"
            "Welcome to AKTWINS!\n"
            "Your HR account has been successfully created.\n\n"
            "We are happy to have you with us!\n\n"
            "Best Regards,\n"
            "AKTWINS HR Management Team"
        )
    }

    try:
        response = requests.post(
            url,
            headers=headers,
            json=payload,
            timeout=15
        )

        if response.status_code in (200, 201, 202):
            print("Welcome email accepted by Brevo")
            return True

        print(
            "Brevo API Error:",
            response.status_code,
            response.text
        )
        return False

    except requests.RequestException as error:
        print("Email sending error:", error)
        return False
