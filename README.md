# Data Cleaning Toolkit

A Python-based data cleaning and validation toolkit designed to transform messy customer datasets into clean, analysis-ready data.

## Overview

This project simulates a real-world data quality workflow. A raw customer dataset containing duplicates, missing values, invalid emails, inconsistent phone numbers, and formatting issues is processed through an automated cleaning pipeline built with Python and Pandas.

The toolkit performs:

* Duplicate detection and removal
* Email validation
* Phone number validation
* Missing value handling
* Name standardization
* Automated cleaning reports
* Export of cleaned datasets

## Project Structure

Data-Cleaning-Toolkit/

├── data/
│   ├── raw/
│   │   └── customer_data_raw.csv
│   │
│   └── cleaned/
│       └── customer_data_clean.csv
│
├── scripts/
│   ├── generate_dirty_data.py
│   └── clean_data.py
│
├── reports/
│   ├── cleaning_metrics.csv
│   └── cleaning_report.txt
│
├── screenshots/
│
├── README.md
├── requirements.txt
└── .gitignore

## Features

### Dataset Generation

Generates realistic customer datasets containing:

* Missing values
* Invalid emails
* Invalid phone numbers
* Duplicate records

### Data Cleaning

The cleaning pipeline:

* Removes duplicate records
* Standardizes customer names
* Validates email addresses
* Validates phone numbers
* Fills missing age values using median imputation

### Reporting

Automatically generates:

* Cleaning metrics report
* Cleaning summary report
* Cleaned output dataset

## Technologies Used

* Python
* Pandas
* NumPy
* CSV Processing
* Git
* GitHub

## Installation

Clone the repository:

git clone https://github.com/FidelCoder7/Data-Cleaning-Toolkit.git

Navigate to the project:

cd Data-Cleaning-Toolkit

Create a virtual environment:

python -m venv venv

Activate the environment:

Windows:
venv\Scripts\activate

Install dependencies:

pip install -r requirements.txt

## Usage

Generate dirty data:

python scripts/generate_dirty_data.py

Run cleaning pipeline:

python scripts/clean_data.py

## Example Output

Original Records: 520

Duplicates Removed: 20

Invalid Emails Removed: 135

Invalid Phones Removed: 82

Missing Ages Filled: 97

Final Records: 283

## Skills Demonstrated

* Data Cleaning
* Data Validation
* Data Quality Assurance
* ETL Fundamentals
* Python Automation
* Pandas
* Data Analysis
* Reporting and Documentation

## Future Improvements

* Interactive dashboard
* Configurable validation rules
* Logging support
* Unit testing
* Multiple file format support
* Command-line interface

## Screenshots

## Raw-data

![Raw-data](screenshots/raw_data.png)

## Clean-data

![Clean-Data](screenshots/clean-data.png)

## Terminal-output.

![Raw-output](screenshots/terminal-output.png)
