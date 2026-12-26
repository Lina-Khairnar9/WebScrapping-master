Automated Smartphone Web Scraping & Data Cleaning

An end-to-end web scraping and data cleaning project that extracts smartphone specifications and pricing from Smartprix, parses raw HTML into a structured dataset, and demonstrates browser automation using Selenium.

Project Files & Workflow

• smartprix.py — Automated Selenium script that navigates Smartprix smartphone listings, handles dynamic page loading, and saves the raw HTML source.
• smartprix.html — Saved raw HTML snapshot of the scraped smartphone pages for reproducible offline parsing.
• smartphones.ipynb — Jupyter Notebook using BeautifulSoup (bs4) and Pandas to parse smartprix.html, extract smartphone features (brand, price, rating, RAM, storage, processor, battery, display), clean missing/messy values, and export the final dataset.
• Scrapped_data.csv — Structured CSV dataset generated from the scraped HTML, ready for analysis and machine learning.
• app.py — Standalone Selenium browser automation demo showing automated search, element selection, and navigation.

Tech Stack

• Language: Python
• Web Scraping & Automation: Selenium, BeautifulSoup (bs4)
• Data Cleaning & Analysis: Pandas, NumPy, Jupyter Notebook

How to Run Locally

1. Clone this repository:bash
git clone https://github.com/Lina-Khairnar9/WebScrapping-master.git
cd WebScrapping-master
Use code with caution.
2. Install required libraries:bash
pip install pandas numpy beautifulsoup4 selenium
Use code with caution.
3. Run Data Parsing & Cleaning (Offline): Open smartphones.ipynb in Jupyter Notebook or VS Code and run all cells to generate Scrapped_data.csv from smartprix.html.
4. Run Selenium Browser Demo:bash
python app.py
Use code with caution.
