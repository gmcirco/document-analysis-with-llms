"""Utility functions for visualization"""

import pymupdf
from pprint import pprint


def pretty(x):
    pprint(x.model_dump() if hasattr(x, "model_dump") else x, sort_dicts=False)


def extract_single_page(pdf_path: str, page_num: int, output_path: str = "page.png"):
    """Extracts a specific page from a PDF and saves it as an image. Assumes
    the PDF is indexed starting from 1."""
    with pymupdf.open(pdf_path) as doc:
        # PyMuPDF pages are 0-indexed, so page 3 is index 2
        page = doc[page_num - 1]
        pix = page.get_pixmap(dpi=150)
        pix.save(output_path)


def split_document(page_images: list[bytes], page_numbers: list[int]) -> list[bytes]:
    """Return selected PNG pages (1-indexed)."""
    return [page_images[n - 1] for n in page_numbers]


def get_pages(segments: dict, page_type: str) -> list[int]:
    """Return page numbers belonging to a category, in segment order."""
    return [
        page
        for segment in segments["segments"]
        if segment["page_type"] == page_type
        for page in segment["pages"]
    ]
