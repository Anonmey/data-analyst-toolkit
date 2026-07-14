# Data Analyst Toolkit

A Python toolkit for automated data analysis, visualization, and professional report generation.

## Features

- CSV/Excel data import and automatic type detection
- Descriptive statistics and correlation analysis
- Automated chart generation (histograms, scatter plots, heatmaps, box plots)
- Professional Excel report output with multiple sheets
- Time series analysis and trend detection
- Data quality checks and outlier detection

## Quick Start

`python
from datoolkit import load_and_analyze

# Load data and generate a full report in one line
report = load_and_analyze("your-data.csv")

# Output as Excel with multiple sheets
report.to_excel("analysis_report.xlsx")

# Or get a summary in the console
print(report.summary())
`

## Installation

`ash
pip install -r requirements.txt
`

## Dependencies

- pandas
- numpy  
- matplotlib
- seaborn
- openpyxl

## Use Cases

- Financial data analysis
- Business intelligence reporting
- Academic research data processing
- ESG/green finance data analysis
- Automated daily/weekly reporting

## License

MIT