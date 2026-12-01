import json
import logging
import os
import re
import time
from datetime import datetime

from twilio.base.exceptions import TwilioRestException
from twilio.rest import Client


# ---------- TWILIO SETTINGS ----------
LOG_FILE = "whatsapp_scheduler.log"

logging.basicConfig(
    filename=LOG_FILE,
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(message)s"
)

ACCOUNT_SID = os.getenv("TWILIO_ACCOUNT_SID")
AUTH_TOKEN = os.getenv("TWILIO_AUTH_TOKEN")
TWILIO_WHATSAPP_NUMBER = os.getenv("TWILIO_WHATSAPP_NUMBER")
CONTENT_SID = os.getenv("TWILIO_CONTENT_SID")

if not all([ACCOUNT_SID, AUTH_TOKEN, TWILIO_WHATSAPP_NUMBER, CONTENT_SID]):
    raise RuntimeError("Twilio setup is missing. Set all four values in the terminal.")

client = Client(ACCOUNT_SID, AUTH_TOKEN)


def get_valid_phone_number():
    while True:
        number = input("Recipient WhatsApp number (example: +919876543210): ").strip()

        if re.fullmatch(r"\+[1-9]\d{7,14}", number):
            return number

        print("Invalid number. Use this format: +919876543210")


def get_future_send_time():
    while True:
        date_text = input("Message send date (YYYY-MM-DD): ").strip()
        time_text = input("Message send time (HH:MM, 24-hour): ").strip()

        try:
            scheduled_time = datetime.strptime(
                f"{date_text} {time_text}",
                "%Y-%m-%d %H:%M"
            )

            if scheduled_time <= datetime.now():
                print("Please enter a future date and time.")
                continue

            return scheduled_time

        except ValueError:
            print("Wrong format. Example: 2026-12-05 and 19:00")


def get_appointment_details():
    appointment_date = input(
        "Appointment date for WhatsApp message (example: 5 December): "
    ).strip()

    appointment_time = input(
        "Appointment time for WhatsApp message (example: 7:00 PM): "
    ).strip()

    return appointment_date, appointment_time


def wait_until(scheduled_time):
    while True:
        seconds_left = (scheduled_time - datetime.now()).total_seconds()

        if seconds_left <= 0:
            return

        minutes, seconds = divmod(int(seconds_left), 60)
        print(f"\rTime remaining: {minutes:02d}:{seconds:02d}", end="", flush=True)
        time.sleep(1)


def send_appointment_reminder(recipient_number, appointment_date, appointment_time):
    try:
        message = client.messages.create(
            to=f"whatsapp:{recipient_number}",
            from_=TWILIO_WHATSAPP_NUMBER,
            content_sid=CONTENT_SID,
            content_variables=json.dumps({
                "1": appointment_date,
                "2": appointment_time
            })
        )

        print("\n\nAppointment reminder sent successfully!")
        print(f"Message SID: {message.sid}")
        logging.info("Message sent to %s | SID: %s", recipient_number, message.sid)

    except TwilioRestException as error:
        print(f"\n\nTwilio error: {error.msg}")
        logging.error("Twilio error: %s", error)

    except Exception as error:
        print(f"\n\nUnexpected error: {error}")
        logging.exception("Unexpected error")


def main():
    print("--- WhatsApp Appointment Reminder Scheduler ---\n")

    recipient_number = get_valid_phone_number()
    scheduled_time = get_future_send_time()
    appointment_date, appointment_time = get_appointment_details()

    print("\nReminder scheduled successfully!")
    print(f"Recipient: {recipient_number}")
    print(f"Send at: {scheduled_time.strftime('%d %B %Y, %I:%M %p')}")
    print(f"Appointment: {appointment_date} at {appointment_time}")
    print("Keep this terminal open. Press Ctrl+C to cancel.")

    try:
        wait_until(scheduled_time)
        send_appointment_reminder(
            recipient_number,
            appointment_date,
            appointment_time
        )

    except KeyboardInterrupt:
        print("\n\nScheduling cancelled.")


if __name__ == "__main__":
    main()