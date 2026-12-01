# Scheduled WhatsApp Reminder Automation

A Python project that schedules WhatsApp appointment reminders using the Twilio WhatsApp API.

## What It Does

- Takes a recipient WhatsApp number
- Lets the user select a future date and time
- Waits until the selected time
- Sends a WhatsApp appointment reminder automatically
- Checks phone-number and time input
- Shows errors if something goes wrong

## Technologies Used

- Python
- Twilio WhatsApp API
- datetime
- Environment Variables
- Logging

## How to Run

1. Install the required library:

```bash
pip install twilio
```

2. Set your Twilio credentials as environment variables.

3. Run the project:

```bash
python main.py
```

## Important Note

This project uses Twilio's trial environment for testing. The trial environment uses an approved WhatsApp appointment reminder template.

Never upload your Twilio Auth Token or other private credentials to GitHub.