import pytest
from talentforge.tools.email_tool import (
    Email,
    EmailTool,
)

@pytest.fixture
def emailTool():
    return EmailTool()

def create_email():
    return Email(
        to=["alice@company.com"],
        cc=["manager@company.com"],
        bcc=["hr@company.com"],
        subject="Leave Approved",
        body="Your leave has been approved."
    )


def test_validate_email(emailTool):
    assert emailTool.validate_email(create_email())

def test_validate_email_empty_subject(emailTool):
    email = Email(
        to=["alice@company.com"],
        subject="",
        body="Hello"
    )

    assert not emailTool.validate_email(email)


def test_count_recipients(emailTool):
    assert emailTool.count_recipients(create_email()) == 3


def test_has_cc(emailTool):
    assert emailTool.has_cc(create_email())


def test_has_bcc(emailTool):
    assert emailTool.has_bcc(create_email())


def test_preview_email(emailTool):
    preview = emailTool.preview_email(create_email())

    assert "Leave Approved" in preview
    assert "alice@company.com" in preview


def test_send_email(emailTool):
    status = emailTool.send_email(create_email())

    assert status.success
    assert status.message == "Email sent successfully."
    assert status.sent_at is not None