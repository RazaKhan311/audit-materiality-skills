#!/usr/bin/env python3
"""
Financial Data Parser for Audit Materiality Calculations

This module provides functionality to parse financial data from various sources:
- Excel files (.xlsx)
- CSV files (.csv)
- PDF files (.pdf)
- Manual data entry via interactive prompts

Author: Audit Materiality Skills
Version: 1.0.0
"""

import sys
import json
from pathlib import Path
from typing import Dict, Any, Optional
from decimal import Decimal


def parse_excel_file(file_path: str) -> Dict[str, Any]:
    """
    Parse financial data from Excel file.

    Expected format:
    - Sheet name: 'Financial Statements' or first sheet
    - Column A: Line item names
    - Column B: Current year amounts
    - Column C: Prior year amounts (optional)

    Args:
        file_path: Path to Excel file

    Returns:
        Dictionary containing financial data
    """
    try:
        import openpyxl
    except ImportError:
        print("Error: openpyxl not installed. Install with: pip install openpyxl")
        sys.exit(1)

    try:
        workbook = openpyxl.load_workbook(file_path, data_only=True)

        # Try to find Financial Statements sheet, otherwise use first sheet
        if 'Financial Statements' in workbook.sheetnames:
            sheet = workbook['Financial Statements']
        else:
            sheet = workbook.active

        financial_data = {}

        # Common line items to look for (case-insensitive)
        line_items = {
            'profit before tax': 'pbt',
            'pbt': 'pbt',
            'total revenue': 'revenue',
            'revenue': 'revenue',
            'total assets': 'assets',
            'assets': 'assets',
            'gross profit': 'gross_profit',
            'total equity': 'equity',
            'equity': 'equity',
            'net assets': 'equity',
            'total expenses': 'expenses',
        }

        # Parse rows
        for row in sheet.iter_rows(min_row=1, values_only=True):
            if not row[0]:
                continue

            line_item = str(row[0]).strip().lower()

            for key, field_name in line_items.items():
                if key in line_item:
                    try:
                        current_value = float(row[1]) if row[1] else 0
                        prior_value = float(row[2]) if len(row) > 2 and row[2] else None

                        financial_data[field_name] = current_value
                        if prior_value:
                            financial_data[f'{field_name}_prior'] = prior_value
                    except (ValueError, TypeError):
                        continue
                    break

        return financial_data

    except Exception as e:
        print(f"Error parsing Excel file: {str(e)}")
        sys.exit(1)


def parse_csv_file(file_path: str) -> Dict[str, Any]:
    """
    Parse financial data from CSV file.

    Expected format:
    - Column 1: Line item names
    - Column 2: Current year amounts
    - Column 3: Prior year amounts (optional)

    Args:
        file_path: Path to CSV file

    Returns:
        Dictionary containing financial data
    """
    try:
        import csv
    except ImportError:
        print("Error: csv module not available")
        sys.exit(1)

    try:
        financial_data = {}

        # Common line items to look for
        line_items = {
            'profit before tax': 'pbt',
            'pbt': 'pbt',
            'total revenue': 'revenue',
            'revenue': 'revenue',
            'total assets': 'assets',
            'assets': 'assets',
            'gross profit': 'gross_profit',
            'total equity': 'equity',
            'equity': 'equity',
            'net assets': 'equity',
            'total expenses': 'expenses',
        }

        with open(file_path, 'r', encoding='utf-8') as csvfile:
            reader = csv.reader(csvfile)

            for row in reader:
                if not row or not row[0]:
                    continue

                line_item = str(row[0]).strip().lower()

                for key, field_name in line_items.items():
                    if key in line_item:
                        try:
                            # Remove commas and convert to float
                            current_value = float(row[1].replace(',', '')) if len(row) > 1 and row[1] else 0
                            prior_value = float(row[2].replace(',', '')) if len(row) > 2 and row[2] else None

                            financial_data[field_name] = current_value
                            if prior_value:
                                financial_data[f'{field_name}_prior'] = prior_value
                        except (ValueError, TypeError, AttributeError):
                            continue
                        break

        return financial_data

    except Exception as e:
        print(f"Error parsing CSV file: {str(e)}")
        sys.exit(1)


def parse_pdf_file(file_path: str) -> Dict[str, Any]:
    """
    Parse financial data from PDF file.

    Note: This is a simplified parser. For complex PDFs, consider manual entry.

    Args:
        file_path: Path to PDF file

    Returns:
        Dictionary containing financial data
    """
    print("PDF parsing is limited. For best results, use Excel/CSV or manual entry.")
    print("Attempting to extract text from PDF...")

    try:
        import PyPDF2
    except ImportError:
        print("Error: PyPDF2 not installed. Install with: pip install PyPDF2")
        print("Please use manual entry instead.")
        return {}

    try:
        financial_data = {}

        with open(file_path, 'rb') as pdffile:
            reader = PyPDF2.PdfReader(pdffile)
            text = ""

            # Extract text from all pages
            for page in reader.pages:
                text += page.extract_text()

        # This is a very basic extraction - may not work for all PDFs
        # For production use, consider more sophisticated PDF parsing

        print("\nExtracted text from PDF. Please verify extracted values:")
        print("=" * 60)
        print(text[:1000])  # Show first 1000 characters
        print("=" * 60)
        print("\nPDF parsing is basic. Recommend manual entry for accuracy.")

        return {}

    except Exception as e:
        print(f"Error parsing PDF file: {str(e)}")
        print("Please use manual entry instead.")
        return {}


def interactive_data_entry() -> Dict[str, Any]:
    """
    Collect financial data through interactive prompts.

    Returns:
        Dictionary containing financial data
    """
    print("\n" + "=" * 70)
    print("INTERACTIVE FINANCIAL DATA ENTRY")
    print("=" * 70)
    print("\nPlease enter financial data for materiality calculation.")
    print("Enter amounts in PKR (without commas).")
    print("Press Enter to skip optional fields.\n")

    data = {}

    # Entity information
    data['entity_name'] = input("Entity Name: ").strip()
    data['year_end'] = input("Year End Date (e.g., December 31, 2024): ").strip()

    # Entity type
    print("\nEntity Type:")
    print("1. Profit-oriented (Listed Company)")
    print("2. Profit-oriented (Private Company)")
    print("3. Not-for-Profit")
    print("4. Financial Institution (Bank/NBFC)")
    print("5. Investment Fund/Holding Company")
    print("6. Other")

    entity_type_choice = input("\nSelect entity type (1-6): ").strip()

    entity_types = {
        '1': 'Listed Company',
        '2': 'Private Company',
        '3': 'Not-for-Profit',
        '4': 'Financial Institution',
        '5': 'Investment Fund',
        '6': 'Other'
    }

    data['entity_type'] = entity_types.get(entity_type_choice, 'Other')

    # Financial figures
    print("\n" + "-" * 70)
    print("KEY FINANCIAL FIGURES (Current Year)")
    print("-" * 70)

    def get_numeric_input(prompt: str, optional: bool = False) -> Optional[float]:
        """Helper function to get numeric input with validation."""
        while True:
            value = input(prompt).strip()

            if not value and optional:
                return None

            if not value:
                print("This field is required. Please enter a value.")
                continue

            try:
                # Remove commas if present
                value = value.replace(',', '')
                return float(value)
            except ValueError:
                print("Invalid number. Please enter a numeric value.")

    # Get financial data
    data['pbt'] = get_numeric_input("Profit Before Tax (PKR): ", optional=True)
    data['revenue'] = get_numeric_input("Total Revenue (PKR): ", optional=True)
    data['assets'] = get_numeric_input("Total Assets (PKR): ", optional=True)
    data['gross_profit'] = get_numeric_input("Gross Profit (PKR): ", optional=True)
    data['equity'] = get_numeric_input("Total Equity/Net Assets (PKR): ", optional=True)

    # Prior year data (optional)
    print("\n" + "-" * 70)
    print("PRIOR YEAR DATA (Optional - for comparison)")
    print("-" * 70)

    include_prior = input("Include prior year data? (y/n): ").strip().lower()

    if include_prior == 'y':
        data['pbt_prior'] = get_numeric_input("Prior Year PBT (PKR): ", optional=True)
        data['revenue_prior'] = get_numeric_input("Prior Year Revenue (PKR): ", optional=True)
        data['prior_year_materiality'] = get_numeric_input("Prior Year Overall Materiality (PKR): ", optional=True)

    # Additional context
    print("\n" + "-" * 70)
    print("ADDITIONAL CONTEXT")
    print("-" * 70)

    print("\nControl Environment Assessment:")
    print("1. Strong")
    print("2. Adequate")
    print("3. Weak")

    control_choice = input("\nSelect control environment (1-3): ").strip()
    control_map = {'1': 'Strong', '2': 'Adequate', '3': 'Weak'}
    data['control_environment'] = control_map.get(control_choice, 'Adequate')

    print("\nHistory of Misstatements:")
    print("1. None or very few minor")
    print("2. Few minor adjustments")
    print("3. Multiple or material adjustments")

    misstatement_choice = input("\nSelect misstatement history (1-3): ").strip()
    misstatement_map = {
        '1': 'None or very few minor',
        '2': 'Few minor adjustments',
        '3': 'Multiple or material adjustments'
    }
    data['misstatement_history'] = misstatement_map.get(misstatement_choice, 'Few minor adjustments')

    is_first_year = input("\nIs this a first-year audit? (y/n): ").strip().lower()
    data['first_year_audit'] = (is_first_year == 'y')

    print("\n" + "=" * 70)
    print("Data entry complete!")
    print("=" * 70 + "\n")

    return data


def validate_financial_data(data: Dict[str, Any]) -> bool:
    """
    Validate that required financial data is present.

    Args:
        data: Dictionary containing financial data

    Returns:
        True if data is valid, False otherwise
    """
    # At minimum, we need at least one benchmark
    required_benchmarks = ['pbt', 'revenue', 'assets', 'gross_profit', 'equity']

    has_benchmark = any(data.get(key) for key in required_benchmarks)

    if not has_benchmark:
        print("Error: No financial benchmarks found.")
        print("Please ensure data includes at least one of: PBT, Revenue, Assets, Gross Profit, or Equity")
        return False

    # Validate that numeric values are positive (except PBT which can be negative)
    for key in required_benchmarks:
        value = data.get(key)
        if value is not None:
            if key != 'pbt' and value < 0:
                print(f"Warning: {key} is negative. This may affect materiality calculation.")
            if key == 'pbt' and value < 0:
                print(f"Note: PBT is negative ({value:,.0f}). Alternative benchmark recommended.")

    return True


def save_to_json(data: Dict[str, Any], output_path: str) -> None:
    """
    Save financial data to JSON file.

    Args:
        data: Financial data dictionary
        output_path: Path to output JSON file
    """
    try:
        with open(output_path, 'w', encoding='utf-8') as f:
            json.dump(data, f, indent=2, default=str)
        print(f"\nFinancial data saved to: {output_path}")
    except Exception as e:
        print(f"Error saving to JSON: {str(e)}")


def main():
    """Main function for standalone execution."""
    import argparse

    parser = argparse.ArgumentParser(
        description='Parse financial data for audit materiality calculations'
    )
    parser.add_argument(
        '--file',
        help='Path to financial data file (Excel, CSV, or PDF)'
    )
    parser.add_argument(
        '--output',
        default='financial_data.json',
        help='Output JSON file path (default: financial_data.json)'
    )
    parser.add_argument(
        '--interactive',
        action='store_true',
        help='Use interactive data entry mode'
    )

    args = parser.parse_args()

    financial_data = {}

    if args.interactive or not args.file:
        # Interactive mode
        financial_data = interactive_data_entry()
    else:
        # File parsing mode
        file_path = Path(args.file)

        if not file_path.exists():
            print(f"Error: File not found: {args.file}")
            sys.exit(1)

        suffix = file_path.suffix.lower()

        if suffix == '.xlsx' or suffix == '.xlsm':
            financial_data = parse_excel_file(str(file_path))
        elif suffix == '.csv':
            financial_data = parse_csv_file(str(file_path))
        elif suffix == '.pdf':
            financial_data = parse_pdf_file(str(file_path))
        else:
            print(f"Error: Unsupported file format: {suffix}")
            print("Supported formats: .xlsx, .csv, .pdf")
            sys.exit(1)

    # Validate data
    if not validate_financial_data(financial_data):
        print("\nData validation failed. Please check your input.")
        sys.exit(1)

    # Save to JSON
    save_to_json(financial_data, args.output)

    # Display summary
    print("\n" + "=" * 70)
    print("FINANCIAL DATA SUMMARY")
    print("=" * 70)
    if 'entity_name' in financial_data:
        print(f"Entity: {financial_data.get('entity_name', 'N/A')}")
        print(f"Year End: {financial_data.get('year_end', 'N/A')}")
        print(f"Type: {financial_data.get('entity_type', 'N/A')}")
        print()

    print("Financial Figures (PKR):")
    print(f"  Profit Before Tax: {financial_data.get('pbt', 'N/A'):,.0f}" if financial_data.get('pbt') is not None else "  Profit Before Tax: N/A")
    print(f"  Total Revenue: {financial_data.get('revenue', 'N/A'):,.0f}" if financial_data.get('revenue') is not None else "  Total Revenue: N/A")
    print(f"  Total Assets: {financial_data.get('assets', 'N/A'):,.0f}" if financial_data.get('assets') is not None else "  Total Assets: N/A")
    print(f"  Gross Profit: {financial_data.get('gross_profit', 'N/A'):,.0f}" if financial_data.get('gross_profit') is not None else "  Gross Profit: N/A")
    print(f"  Total Equity: {financial_data.get('equity', 'N/A'):,.0f}" if financial_data.get('equity') is not None else "  Total Equity: N/A")
    print("=" * 70)


if __name__ == '__main__':
    main()
