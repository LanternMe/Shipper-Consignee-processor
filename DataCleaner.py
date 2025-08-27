import csv
import re

def normalize_name(name):
    """
    Normalize company names for deduplication:
    - Strips whitespace, standardizes punctuation, casing, and common suffixes.
    - Converts to Title Case for readability.
    """
    name = name.strip()
    name = " ".join(name.split())
    # Remove spaces before and after punctuation
    name = re.sub(r'\s*([.,])\s*', r'\1', name)
    # Remove periods and commas between words (e.g., "Co.,Ltd" -> "Co Ltd")
    name = re.sub(r'([a-z])[,\.]+([a-z])', r'\1 \2', name)
    name = name.lower()
    # Remove periods in abbreviations (e.g., "P.A.N" -> "PAN")
    name = re.sub(r'\b([a-z])\.', r'\1', name)
    # Standardize common suffixes
    replacements = {
        r'\blimited\b': 'ltd',
        r'\bltd\.?\b': 'ltd',
        r'\bcompany\b': 'co',
        r'\bco\.?\b': 'co',
        r'\bcorporation\b': 'corp',
        r'\bcorp\.?\b': 'corp',
        r'\bp\.a\.n\b': 'pan',
        r'\bpan\b': 'pan',
    }
    for pattern, replacement in replacements.items():
        name = re.sub(pattern, replacement, name)
    # Remove trailing punctuation
    name = name.rstrip('.,')
    # Title case for readability
    name = name.title()
    return name

if __name__ == "__main__":
    unique_pairs = set()
    with open('data-input.txt', 'r', encoding="utf-8") as file:
        for line in file:
            parts = line.strip().split("\t")
            if len(parts) == 2:
                shipper = normalize_name(parts[0])
                cosignee = normalize_name(parts[1])
                unique_pairs.add((shipper, cosignee))

    # Write the unique pairs to a CSV file
    with open('unique-pairs.csv', 'w', encoding="utf-8", newline='') as csvfile:
        writer = csv.writer(csvfile)
        writer.writerow(["Shipper", "Consignee"])
        for shipper, cosignee in sorted(unique_pairs):
            writer.writerow([shipper, cosignee])