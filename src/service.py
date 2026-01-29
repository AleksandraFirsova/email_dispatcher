from datetime import date
from typing import List

from src.email import Email
from src.status import Status


class EmailService:
    def __init__(self, email: Email):
        self.email = email

    def add_send_date(self) -> str:
        return date.today().isoformat()

    def send_email(self) -> List[Email]:
        results = []

        for recipient in self.email.recipients:
            sent_email = Email(
                subject=self.email.subject,
                body=self.email.body,
                sender=self.email.sender,
                recipients=[recipient],
                date=self.add_send_date(),
                short_body=self.email.short_body,
                status=(
                    Status.SENT
                    if self.email.status == Status.READY
                    else Status.FAILED
                ),
            )

            results.append(sent_email)

        return results


class LoggingEmailService(EmailService):
    def send_email(self) -> List[Email]:
        results = super().send_email()

        with open("send.log", "a", encoding="utf-8") as f:
            for email in results:
                recipients_str = ", ".join([r.address for r in email.recipients])
                f.write(
                    f"{email.date} | Status: {email.status} | "
                    f"From: {email.sender.address} | To: {recipients_str} | "
                    f"Subject: {email.subject}\n"
                )

        return results
