# Research Portal – Financial Extraction Tool

## Overview
This project implements a minimal research portal that extracts structured income statement line items from financial documents and generates analyst-ready Excel output.

The system focuses on deterministic extraction to avoid hallucinated values and ensures reliable numeric data parsing.

---

## Features
- Upload financial statement document
- Extract key income statement line items
- Structured numeric data extraction
- Export results to Excel format
- Minimal and clean research portal design

---

## Tech Stack
- Python
- Flask
- Pandas
- OpenPyXL (for Excel generation)

---

## Project Structure

research-portal/
│
├── templates/
├── extractor.py
├── main.py
├── requirements.txt
└── README.md

---

## How to Run

1. Install dependencies:
   pip install -r requirements.txt

2. Run the application:
   python main.py

3. Open browser and go to:
   http://127.0.0.1:5000/

---

## Purpose

This project was built as part of an assignment to demonstrate structured financial data extraction and clean system design.

