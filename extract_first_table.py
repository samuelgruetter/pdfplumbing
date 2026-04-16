#!/usr/bin/env python3
"""Extract the first table found in a PDF and output it as CSV to stdout."""

import sys
import csv
import io

def extract_first_table(pdf_path):
    try:
        import pdfplumber
    except ImportError:
        print("Error: pdfplumber is not installed. Run: pip install pdfplumber", file=sys.stderr)
        sys.exit(1)

    with pdfplumber.open(pdf_path) as pdf:
        for page_num, page in enumerate(pdf.pages, start=1):
            tables = page.extract_tables()
            if tables:
                table = tables[0]
                # Filter out completely empty rows
                table = [row for row in table if any(cell and cell.strip() for cell in row)]
                if table:
                    writer = csv.writer(sys.stdout)
                    for row in table:
                        # Normalize cells: replace None with empty string
                        writer.writerow([cell if cell is not None else "" for cell in row])
                    return

    print("No tables found in the PDF.", file=sys.stderr)
    sys.exit(1)


if __name__ == "__main__":
    if len(sys.argv) != 2:
        print(f"Usage: {sys.argv[0]} <path/to/file.pdf>", file=sys.stderr)
        sys.exit(1)

    extract_first_table(sys.argv[1])
