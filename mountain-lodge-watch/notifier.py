import os
import smtplib
from email.mime.text import MIMEText

from scrapers.base import AvailabilitySlot

SMTP_HOST = "smtp.gmail.com"
SMTP_PORT = 465


def send_availability_email(to_addr: str, slots: list[AvailabilitySlot]) -> None:
    gmail_address = os.environ["GMAIL_ADDRESS"]
    gmail_app_password = os.environ["GMAIL_APP_PASSWORD"]

    lines = [
        f"- {s.lodge_name} / {s.stay_date.isoformat()} / {s.room_type} / {s.party_size}名"
        f" / {s.detail_url}"
        for s in slots
    ]
    body = "空きが見つかりました:\n\n" + "\n".join(lines)

    msg = MIMEText(body, _charset="utf-8")
    msg["Subject"] = f"【山小屋空室通知】{len(slots)}件の空きを検知"
    msg["From"] = gmail_address
    msg["To"] = to_addr

    with smtplib.SMTP_SSL(SMTP_HOST, SMTP_PORT) as server:
        server.login(gmail_address, gmail_app_password)
        server.sendmail(gmail_address, [to_addr], msg.as_string())
