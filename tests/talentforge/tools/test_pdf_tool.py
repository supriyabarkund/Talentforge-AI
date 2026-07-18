# from pathlib import Path

import pytest
from reportlab.pdfgen import canvas

from talentforge.tools.pdf_tool import PDFTool


@pytest.fixture
def sample_pdf(tmp_path):
    pdf_path = tmp_path / "sample.pdf"

    c = canvas.Canvas(str(pdf_path))
    c.drawString(100, 750, "Hello TalentForge")
    c.drawString(100, 730, "Python Developer Resume")
    c.save()

    return str(pdf_path)


@pytest.fixture
def pdf_tool():
    return PDFTool()


def test_read_pdf(pdf_tool, sample_pdf):
    content = pdf_tool.read_pdf(sample_pdf)

    assert content.metadata.file_name == "sample.pdf"
    assert "Hello TalentForge" in content.text


def test_page_count(pdf_tool, sample_pdf):
    assert pdf_tool.get_page_count(sample_pdf) == 1


def test_extract_page(pdf_tool, sample_pdf):
    page = pdf_tool.extract_page(sample_pdf, 1)

    assert "Python Developer Resume" in page


def test_invalid_page(pdf_tool, sample_pdf):
    with pytest.raises(ValueError):
        pdf_tool.extract_page(sample_pdf, 5)


def test_contains_keyword(pdf_tool, sample_pdf):
    assert pdf_tool.contains_keyword(sample_pdf, "TalentForge")
    assert not pdf_tool.contains_keyword(sample_pdf, "Java")


def test_word_count(pdf_tool, sample_pdf):
    count = pdf_tool.word_count(sample_pdf)

    assert count > 0


def test_is_empty(pdf_tool, sample_pdf):
    assert not pdf_tool.is_empty(sample_pdf)


def test_get_metadata(pdf_tool, sample_pdf):
    metadata = pdf_tool.get_metadata(sample_pdf)

    assert metadata.file_name == "sample.pdf"
    assert metadata.total_pages == 1


def test_get_file_name(pdf_tool, sample_pdf):
    assert pdf_tool.get_file_name(sample_pdf) == "sample.pdf"


def test_file_not_found(pdf_tool):
    with pytest.raises(FileNotFoundError):
        pdf_tool.read_pdf("missing.pdf")