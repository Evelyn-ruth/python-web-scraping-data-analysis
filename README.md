# Python Web Scraping & Data Analysis

A complete Python data extraction and analysis workflow demonstrating web scraping, data cleaning, exploratory data analysis, visualisation, and Excel export.

## Project Overview

This project demonstrates how publicly available web data can be collected programmatically, transformed into a structured dataset, analysed using Python, and delivered in practical Excel formats.

The workflow covers the complete process from data extraction to analysis and final data delivery.

## Objectives

- Extract structured information from a public website
- Automate the data collection process using Python
- Store extracted data in CSV and Excel formats
- Inspect and clean the collected dataset
- Perform exploratory data analysis
- Identify patterns within the dataset
- Create data visualisations
- Export a cleaned dataset for further use

## Data Source

The project uses Quotes to Scrape, a website specifically designed for practising web scraping.

The extracted information includes:

- Quote text
- Author
- Tags

The scraper collects the available records and converts them into structured tabular data.

## Tools & Technologies

- Python
- Requests
- BeautifulSoup
- Pandas
- Matplotlib
- Jupyter Notebook
- Microsoft Excel

## Project Workflow

```text
Public Website
      ↓
Python Web Scraper
      ↓
Raw Data Extraction
      ↓
CSV / Excel Export
      ↓
Data Cleaning
      ↓
Exploratory Data Analysis
      ↓
Data Visualisation
      ↓
Cleaned Excel Dataset
Data Extraction

The scraper uses Python to send requests to the target website and BeautifulSoup to parse the returned HTML.

Pandas is then used to structure the extracted information into a DataFrame before exporting the results to CSV and Excel.

Data Cleaning

The extracted dataset was inspected for:

Missing values
Duplicate records
Data consistency
Column structure

Duplicate records were removed where applicable before the cleaned dataset was exported.

Exploratory Data Analysis

The analysis examines the distribution of quotes across authors and tags.

Key analyses include:

Top authors by number of quotes
Most common quote tags
Number of unique authors
Number of unique tags
Missing-value analysis
Duplicate-record analysis
Visualisations

The project includes bar charts showing:

Top 10 authors by number of quotes
Top 10 quote tags

These visualisations provide a quick way to identify patterns in the extracted data.

Deliverables
Python web scraper
Raw CSV dataset
Raw Excel dataset
Cleaned Excel dataset
Jupyter Notebook containing the analysis
Data visualisations
Portfolio presentation images
Project Structure
python-web-scraping-data-analysis/
│
├── images/
│   ├── portfolio_image_1.png
│   ├── portfolio_image_2.png
│   ├── website.png
│   ├── excel.png
│   ├── notebook.png
│   ├── chart1.png
│   └── chart2.png
│
├── scraper.py
├── analysis.ipynb
├── quotes.csv
├── quotes.xlsx
├── cleaned_quotes.xlsx
├── README.md
└── .gitignore
Skills Demonstrated

This project demonstrates practical experience with:

Web scraping
Automated data extraction
HTML parsing
Data cleaning
Exploratory data analysis
Data visualisation
Pandas DataFrames
CSV and Excel data handling
Jupyter Notebook workflows
Python automation
Portfolio

The project was created as a practical demonstration of a complete Python data workflow, from collecting raw web data to producing structured, analysed, and presentation-ready outputs.