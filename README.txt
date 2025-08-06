🕸️ Alibaba RFQ Scraper – Internship Assignment

This project is a web scraping script that extracts Request for Quotations (RFQs) 
from Alibaba's RFQ portal using Playwright. It automates the browser to 
fetch RFQ data across 100 pages and stores the results in a structured CSV file.

⏱️ Performance

Scraped: ~2000 RFQs
Pages: 100
Time Taken: ~207 seconds on headless Chromium

✅ Features
Scrapes 100 pages (or until pagination ends) of RFQ listings

Extracted fields:
Title
Quantity
Country
Date
RFQ Link
Uses Playwright for reliable dynamic content handling
Saves data as alibaba_rfqs_playwright.csv

Files Included

ali_scraping.py: Main Python script using Playwright
alibaba_rfqs_playwright.csv: Output file containing scraped RFQ data
README.txt: This documentation file

3. Install dependencies

pip install playwright pandas

Run playwright install after installing the requirements to download the necessary browser binaries.

4. Run the scraper

python ali_scraping.py

