import pdfplumber
import re

def extract_text(file_path):
    text = ""
    with pdfplumber.open(file_path) as pdf:
        for page in pdf.pages:
            text += page.extract_text() + "\n"
    return text


def extract_financial_data(text):
    data = {}

    patterns = {
        "Revenue": r"Revenue\s+([\d,]+)",
        "Operating Expenses": r"Operating Expenses\s+([\d,]+)",
        "Net Income": r"Net Income\s+([\d,]+)"
    }

    for key, pattern in patterns.items():
        match = re.search(pattern, text, re.IGNORECASE)
        if match:
            data[key] = match.group(1)
        else:
            data[key] = "NOT FOUND"

    return data
