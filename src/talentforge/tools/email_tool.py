from dataclasses import dataclass, field
from datetime import datetime
from typing import List

from .base_tool import BaseTool

@dataclass(frozen=True)
class Email:
    to: List[str]
    subject: str
    body: str
    cc: List[str] = field(default_factory=list)
    bcc: List[str] = field(default_factory=list)


@dataclass
class EmailStatus:
    success: bool
    message: str
    sent_at: datetime


class EmailTool(BaseTool):
    """Mock email service."""

    SUPPORTED_ACTIONS = {
        "send_email": ("send_email", ["to", "subject", "body", "cc", "bcc"]),
        # "validate_email": ("validate_email", ["to", "subject", "body"]),
        # "count_recipients": ("count_recipients", ["to", "cc", "bcc"]),
        # "has_cc": ("has_cc", ["cc"]),
        # "has_bcc": ("has_bcc", ["bcc"]),
        # "preview_email": ("preview_email", ["to", "subject", "body"]),
    }
    
    def send_email(self, to: list[str],
    subject: str,
    body: str,
    cc: list[str] | None = None,
    bcc: list[str] | None = None) -> EmailStatus:
        print("========== EMAIL ==========")
        if self.validate_email(to, subject, body):
            print(f"failed for email : {to}")
        print(f"To      : {', '.join(to)}")

        if cc:
            print(f"CC      : {', '.join(cc)}")

        if bcc:
            print(f"BCC     : {', '.join(bcc)}")

        print(f"Subject : {subject}")
        print("----------------------------")
        print(body)
        print("============================")

        return EmailStatus(
            success=True,
            message="Email sent successfully.",
            sent_at=datetime.now()
        )

    def validate_email(self, to: list[str],
    subject: str,
    body: str) -> bool:
        return (
            len(to) > 0
            and subject.strip() != ""
            and body.strip() != ""
        )

    def count_recipients(self, email: Email) -> int:
        return (
            len(email.to)
            + len(email.cc)
            + len(email.bcc)
        )

    def has_cc(self, email: Email) -> bool:
        return len(email.cc) > 0

    def has_bcc(self, email: Email) -> bool:
        return len(email.bcc) > 0

    def preview_email(self, email: Email) -> str:
        return (
            f"To: {', '.join(email.to)}\n"
            f"Subject: {email.subject}\n\n"
            f"{email.body}"
        )