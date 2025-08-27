# Shipper-Consignee Processor

A Python script for processing and deduplicating shipper-consignee data from logistics operations.

## Overview

This tool processes tab-separated data containing shipper and consignee information, normalizes company names, and outputs unique pairs in CSV format. It's designed to handle common data quality issues like inconsistent formatting, extra spaces, and naming variations.

## Features

- **Data Normalization**: Standardizes company names for consistent processing
- **Deduplication**: Removes duplicate shipper-consignee pairs
- **CSV Output**: Generates clean, formatted CSV files
- **Text Cleaning**: Handles common formatting issues like extra spaces and punctuation

## Requirements

- Python 3.6+
- Standard library modules: `csv`, `re`

## Usage

1. Place your input data in a file named `data-input.txt`
2. Ensure the file is tab-separated with shipper and consignee columns
3. Run the script:
   ```bash
   python DataCleaner.py
   ```
4. The script will generate `unique-pairs.csv` with the processed results

## Input Format

The script expects tab-separated values:

```
ShipperName    ConsigneeName
Company A      Company B
Company C      Company D
```

## Output Format

The script generates a CSV file with headers:

```csv
Shipper,Consignee
Company A,Company B
Company C,Company D
```

## Data Processing

The normalization process includes:

- Removing extra whitespace
- Standardizing punctuation
- Converting to consistent casing
- Handling common company suffixes (Ltd, Co, Corp, etc.)

## License

This project is for internal business use.
