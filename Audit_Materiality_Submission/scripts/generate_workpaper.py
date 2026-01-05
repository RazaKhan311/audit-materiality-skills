#!/usr/bin/env python3
"""
Audit Working Paper Generator

Generates professional audit working papers in DOCX format for materiality calculations.
Complies with ISA 320 documentation requirements and ICAP formatting standards.

Author: Audit Materiality Skills
Version: 1.0.0
"""

import sys
import json
from pathlib import Path
from typing import Dict, Any, Optional
from datetime import datetime


def generate_materiality_workpaper(
    calculation_type: str,
    financial_data: Dict[str, Any],
    calculation_result: Dict[str, Any],
    output_path: str,
    preparer_name: str = "",
    reviewer_name: str = ""
) -> None:
    """
    Generate audit working paper for materiality calculation.

    Args:
        calculation_type: Type of calculation ('overall', 'planning', 'performance', 'triviality')
        financial_data: Financial and entity data
        calculation_result: Calculation results
        output_path: Path for output DOCX file
        preparer_name: Name of preparer
        reviewer_name: Name of reviewer
    """
    try:
        from docx import Document
        from docx.shared import Inches, Pt, RGBColor
        from docx.enum.text import WD_ALIGN_PARAGRAPH
        from docx.enum.style import WD_STYLE_TYPE
    except ImportError:
        print("Error: python-docx not installed.")
        print("Install with: pip install python-docx")
        sys.exit(1)

    # Create document
    doc = Document()

    # Set document margins (narrower for more space)
    sections = doc.sections
    for section in sections:
        section.top_margin = Inches(0.75)
        section.bottom_margin = Inches(0.75)
        section.left_margin = Inches(0.75)
        section.right_margin = Inches(0.75)

    # ===== HEADER =====
    header_table = doc.add_table(rows=4, cols=2)
    header_table.style = 'Table Grid'

    # Row 1: Client name
    header_table.rows[0].cells[0].text = 'CLIENT NAME:'
    header_table.rows[0].cells[1].text = financial_data.get('entity_name', 'N/A')

    # Row 2: Year end
    header_table.rows[1].cells[0].text = 'YEAR END:'
    header_table.rows[1].cells[1].text = financial_data.get('year_end', 'N/A')

    # Row 3: Working paper reference
    wp_ref = _get_wp_reference(calculation_type)
    header_table.rows[2].cells[0].text = 'WORKING PAPER REF:'
    header_table.rows[2].cells[1].text = wp_ref

    # Row 4: Title
    title = _get_wp_title(calculation_type)
    header_table.rows[3].cells[0].text = 'SUBJECT:'
    header_table.rows[3].cells[1].text = title

    # Style header
    for row in header_table.rows:
        for cell in row.cells:
            cell.paragraphs[0].runs[0].font.size = Pt(10)
            cell.paragraphs[0].runs[0].font.name = 'Arial'

    # Make first column bold
    for row in header_table.rows:
        row.cells[0].paragraphs[0].runs[0].font.bold = True

    doc.add_paragraph()  # Spacing

    # ===== CONTENT =====
    if calculation_type == 'overall':
        _add_overall_materiality_content(doc, financial_data, calculation_result)
    elif calculation_type == 'planning':
        _add_planning_materiality_content(doc, financial_data, calculation_result)
    elif calculation_type == 'performance':
        _add_performance_materiality_content(doc, financial_data, calculation_result)
    elif calculation_type == 'triviality':
        _add_triviality_content(doc, financial_data, calculation_result)

    doc.add_paragraph()  # Spacing

    # ===== SIGN-OFF SECTION =====
    doc.add_paragraph().add_run('PREPARER & REVIEWER SIGN-OFF').bold = True

    signoff_table = doc.add_table(rows=3, cols=4)
    signoff_table.style = 'Table Grid'

    # Headers
    signoff_table.rows[0].cells[0].text = 'Role'
    signoff_table.rows[0].cells[1].text = 'Name'
    signoff_table.rows[0].cells[2].text = 'Signature'
    signoff_table.rows[0].cells[3].text = 'Date'

    # Preparer
    signoff_table.rows[1].cells[0].text = 'Prepared by:'
    signoff_table.rows[1].cells[1].text = preparer_name
    signoff_table.rows[1].cells[2].text = ''
    signoff_table.rows[1].cells[3].text = datetime.now().strftime('%d-%b-%Y')

    # Reviewer
    signoff_table.rows[2].cells[0].text = 'Reviewed by:'
    signoff_table.rows[2].cells[1].text = reviewer_name
    signoff_table.rows[2].cells[2].text = ''
    signoff_table.rows[2].cells[3].text = ''

    # Style sign-off table
    for row in signoff_table.rows:
        for cell in row.cells:
            cell.paragraphs[0].runs[0].font.size = Pt(10)
            cell.paragraphs[0].runs[0].font.name = 'Arial'

    # Bold header row
    for cell in signoff_table.rows[0].cells:
        cell.paragraphs[0].runs[0].font.bold = True

    # Save document
    doc.save(output_path)
    print(f"\nWorking paper generated: {output_path}")


def _get_wp_reference(calculation_type: str) -> str:
    """Get working paper reference based on calculation type."""
    references = {
        'overall': 'PL-03.1',
        'planning': 'PL-03.2',
        'performance': 'PL-03.3',
        'triviality': 'PL-03.4',
    }
    return references.get(calculation_type, 'PL-03')


def _get_wp_title(calculation_type: str) -> str:
    """Get working paper title based on calculation type."""
    titles = {
        'overall': 'Determination of Overall Materiality (ISA 320.10)',
        'planning': 'Determination of Planning Materiality (ISA 320.10)',
        'performance': 'Determination of Performance Materiality (ISA 320.11)',
        'triviality': 'Determination of Clearly Trivial Threshold (ISA 450.A2)',
    }
    return titles.get(calculation_type, 'Materiality Determination')


def _add_overall_materiality_content(doc, financial_data: Dict, result: Dict) -> None:
    """Add content for overall materiality working paper."""
    from docx.shared import Pt

    # Section 1: Benchmark Selection
    doc.add_paragraph().add_run('1. BENCHMARK SELECTION').bold = True

    p = doc.add_paragraph()
    p.add_run('Benchmarks Considered:\n').font.size = Pt(10)

    # Show all available benchmarks
    all_benchmarks = result.get('alternative_benchmarks', {})
    all_benchmarks[result['benchmark']['key']] = {
        'name': result['benchmark']['name'],
        'value': result['benchmark']['value'],
    }

    for key, data in all_benchmarks.items():
        p = doc.add_paragraph(style='List Bullet')
        p.add_run(f"{data['name']}: PKR {data['value']:,.0f}").font.size = Pt(10)

    p = doc.add_paragraph()
    p.add_run(f"\nBenchmark Selected: {result['benchmark']['name']}\n\n").bold = True
    p.runs[0].font.size = Pt(10)

    # Rationale
    p.add_run('Rationale:\n').font.size = Pt(10)
    for rationale_item in result.get('rationale', []):
        doc.add_paragraph(rationale_item, style='List Bullet').runs[0].font.size = Pt(10)

    doc.add_paragraph()  # Spacing

    # Section 2: Calculation
    doc.add_paragraph().add_run('2. OVERALL MATERIALITY CALCULATION').bold = True

    calc_table = doc.add_table(rows=4, cols=2)
    calc_table.style = 'Table Grid'

    calc_table.rows[0].cells[0].text = 'Benchmark Amount:'
    calc_table.rows[0].cells[1].text = f"PKR {result['benchmark']['value']:,.0f}"

    calc_table.rows[1].cells[0].text = 'Percentage Applied:'
    calc_table.rows[1].cells[1].text = (
        f"{result['percentage']['display']} "
        f"(ISA 320.A8 range: {result['percentage']['min']*100:.0f}% - {result['percentage']['max']*100:.0f}%)"
    )

    calc_table.rows[2].cells[0].text = 'Calculated Materiality:'
    calc_table.rows[2].cells[1].text = f"PKR {result['materiality']['calculated']:,.2f}"

    calc_table.rows[3].cells[0].text = 'Rounded Materiality:'
    calc_table.rows[3].cells[1].text = f"PKR {result['materiality']['rounded']:,.0f}"

    # Style calc table
    for row in calc_table.rows:
        for cell in row.cells:
            cell.paragraphs[0].runs[0].font.size = Pt(10)
            cell.paragraphs[0].runs[0].font.name = 'Arial'

    # Bold last row
    for cell in calc_table.rows[3].cells:
        cell.paragraphs[0].runs[0].font.bold = True

    doc.add_paragraph()  # Spacing

    # Section 3: Prior Year Comparison (if available)
    if 'prior_year_comparison' in result:
        doc.add_paragraph().add_run('3. PRIOR YEAR COMPARISON').bold = True

        pyc = result['prior_year_comparison']

        comp_table = doc.add_table(rows=4, cols=2)
        comp_table.style = 'Table Grid'

        comp_table.rows[0].cells[0].text = 'Prior Year Materiality:'
        comp_table.rows[0].cells[1].text = f"PKR {pyc['prior_materiality']:,.0f}"

        comp_table.rows[1].cells[0].text = 'Current Year Materiality:'
        comp_table.rows[1].cells[1].text = f"PKR {pyc['current_materiality']:,.0f}"

        comp_table.rows[2].cells[0].text = 'Change (Amount):'
        comp_table.rows[2].cells[1].text = f"PKR {pyc['change_amount']:+,.0f}"

        comp_table.rows[3].cells[0].text = 'Change (Percentage):'
        comp_table.rows[3].cells[1].text = pyc['change_display']

        # Style
        for row in comp_table.rows:
            for cell in row.cells:
                cell.paragraphs[0].runs[0].font.size = Pt(10)

        doc.add_paragraph()  # Spacing

    # Section 4: ISA 320 Compliance
    doc.add_paragraph().add_run('4. ISA 320 COMPLIANCE').bold = True

    compliance_points = [
        "Per ISA 320.10: Overall materiality for the financial statements as a whole has been determined.",
        "Per ISA 320.A8: Benchmark and percentage applied are within ISA guidance.",
        "Per ISA 320.14(a): This determination is documented as required.",
        f"Entity type ({financial_data.get('entity_type', 'N/A')}) considered in benchmark selection.",
    ]

    for point in compliance_points:
        doc.add_paragraph(point, style='List Bullet').runs[0].font.size = Pt(10)


def _add_planning_materiality_content(doc, financial_data: Dict, result: Dict) -> None:
    """Add content for planning materiality working paper."""
    from docx.shared import Pt

    # Section 1: Summary
    doc.add_paragraph().add_run('1. PLANNING MATERIALITY DETERMINATION').bold = True

    summary_table = doc.add_table(rows=3, cols=2)
    summary_table.style = 'Table Grid'

    summary_table.rows[0].cells[0].text = 'Overall Materiality:'
    summary_table.rows[0].cells[1].text = f"PKR {result['overall_materiality']:,.0f}"

    summary_table.rows[1].cells[0].text = 'Planning Materiality:'
    summary_table.rows[1].cells[1].text = f"PKR {result['planning_materiality']:,.0f}"

    summary_table.rows[2].cells[0].text = 'Relationship:'
    if result['equals_overall']:
        summary_table.rows[2].cells[1].text = 'Planning Materiality EQUALS Overall Materiality'
    else:
        summary_table.rows[2].cells[1].text = f"Adjustment factor: {result['adjustment_factor']:.2f}"

    # Style
    for row in summary_table.rows:
        for cell in row.cells:
            cell.paragraphs[0].runs[0].font.size = Pt(10)

    # Bold planning materiality row
    summary_table.rows[1].cells[0].paragraphs[0].runs[0].font.bold = True
    summary_table.rows[1].cells[1].paragraphs[0].runs[0].font.bold = True

    doc.add_paragraph()

    # Section 2: Rationale
    doc.add_paragraph().add_run('2. RATIONALE').bold = True

    for rationale_item in result.get('rationale', []):
        doc.add_paragraph(rationale_item, style='List Bullet').runs[0].font.size = Pt(10)

    doc.add_paragraph()

    # Section 3: ISA 320 Compliance
    doc.add_paragraph().add_run('3. ISA 320 COMPLIANCE').bold = True

    compliance_points = [
        "Per ISA 320.10: Planning materiality for the financial statements as a whole has been determined.",
        "Planning materiality is typically the same as overall materiality.",
        "Performance materiality (ISA 320.11) is used to address aggregation risk and specific risk factors.",
    ]

    for point in compliance_points:
        doc.add_paragraph(point, style='List Bullet').runs[0].font.size = Pt(10)


def _add_performance_materiality_content(doc, financial_data: Dict, result: Dict) -> None:
    """Add content for performance materiality working paper."""
    from docx.shared import Pt

    # Section 1: Summary
    doc.add_paragraph().add_run('1. PERFORMANCE MATERIALITY DETERMINATION').bold = True

    summary_table = doc.add_table(rows=3, cols=2)
    summary_table.style = 'Table Grid'

    summary_table.rows[0].cells[0].text = 'Overall Materiality:'
    summary_table.rows[0].cells[1].text = f"PKR {result['overall_materiality']:,.0f}"

    summary_table.rows[1].cells[0].text = 'Percentage Applied:'
    summary_table.rows[1].cells[1].text = (
        f"{result['percentage']['display']} of Overall Materiality "
        f"(Range: {result['percentage']['min']*100:.0f}%-{result['percentage']['max']*100:.0f}%)"
    )

    summary_table.rows[2].cells[0].text = 'Performance Materiality:'
    summary_table.rows[2].cells[1].text = f"PKR {result['performance_materiality']:,.0f}"

    # Style
    for row in summary_table.rows:
        for cell in row.cells:
            cell.paragraphs[0].runs[0].font.size = Pt(10)

    # Bold PM row
    summary_table.rows[2].cells[0].paragraphs[0].runs[0].font.bold = True
    summary_table.rows[2].cells[1].paragraphs[0].runs[0].font.bold = True

    doc.add_paragraph()

    # Section 2: Risk Factor Assessment
    doc.add_paragraph().add_run('2. RISK FACTOR ASSESSMENT').bold = True

    if result['risk_assessment']['factors']:
        risk_table = doc.add_table(rows=len(result['risk_assessment']['factors']) + 1, cols=3)
        risk_table.style = 'Table Grid'

        # Headers
        risk_table.rows[0].cells[0].text = 'Risk Factor'
        risk_table.rows[0].cells[1].text = 'Adjustment'
        risk_table.rows[0].cells[2].text = 'Reasoning'

        # Bold headers
        for cell in risk_table.rows[0].cells:
            cell.paragraphs[0].runs[0].font.bold = True

        # Factors
        for i, factor in enumerate(result['risk_assessment']['factors'], 1):
            risk_table.rows[i].cells[0].text = factor['factor']
            adj_sign = '+' if factor['adjustment'] >= 0 else ''
            risk_table.rows[i].cells[1].text = f"{adj_sign}{factor['adjustment']*100:.0f}%"
            risk_table.rows[i].cells[2].text = factor['reasoning']

        # Style
        for row in risk_table.rows:
            for cell in row.cells:
                cell.paragraphs[0].runs[0].font.size = Pt(9)
    else:
        doc.add_paragraph("No specific risk factors identified. Using default percentage.").runs[0].font.size = Pt(10)

    doc.add_paragraph()

    # Section 3: Purpose and Application
    doc.add_paragraph().add_run('3. PURPOSE AND APPLICATION').bold = True

    purpose_points = [
        "Performance materiality is used to assess risks of material misstatement (ISA 320.11)",
        "Determines the nature, timing, and extent of further audit procedures",
        "Reduces to appropriately low level the probability that aggregate of uncorrected and undetected misstatements exceeds overall materiality (ISA 320.A12)",
    ]

    for point in purpose_points:
        doc.add_paragraph(point, style='List Bullet').runs[0].font.size = Pt(10)


def _add_triviality_content(doc, financial_data: Dict, result: Dict) -> None:
    """Add content for triviality threshold working paper."""
    from docx.shared import Pt

    # Section 1: Summary
    doc.add_paragraph().add_run('1. CLEARLY TRIVIAL THRESHOLD DETERMINATION').bold = True

    summary_table = doc.add_table(rows=4, cols=2)
    summary_table.style = 'Table Grid'

    summary_table.rows[0].cells[0].text = 'Overall Materiality:'
    summary_table.rows[0].cells[1].text = f"PKR {result['overall_materiality']:,.0f}"

    summary_table.rows[1].cells[0].text = 'Performance Materiality:'
    summary_table.rows[1].cells[1].text = f"PKR {result['performance_materiality']:,.0f}"

    summary_table.rows[2].cells[0].text = 'Percentage Applied:'
    summary_table.rows[2].cells[1].text = (
        f"{result['percentage']['display']} of Overall Materiality "
        f"(Range: {result['percentage']['min']*100:.0f}%-{result['percentage']['max']*100:.0f}%)"
    )

    summary_table.rows[3].cells[0].text = 'Clearly Trivial Threshold:'
    summary_table.rows[3].cells[1].text = f"PKR {result['triviality_threshold']:,.0f}"

    # Style
    for row in summary_table.rows:
        for cell in row.cells:
            cell.paragraphs[0].runs[0].font.size = Pt(10)

    # Bold threshold row
    summary_table.rows[3].cells[0].paragraphs[0].runs[0].font.bold = True
    summary_table.rows[3].cells[1].paragraphs[0].runs[0].font.bold = True

    doc.add_paragraph()

    # Section 2: Definition
    doc.add_paragraph().add_run('2. DEFINITION (ISA 450.A2)').bold = True

    doc.add_paragraph(result['isa_450_guidance']['definition']).runs[0].font.size = Pt(10)

    doc.add_paragraph()
    p = doc.add_paragraph()
    p.add_run('Important Clarification:\n').bold = True
    p.runs[0].font.size = Pt(10)
    p.add_run(result['isa_450_guidance']['clarification']).font.size = Pt(10)

    doc.add_paragraph()

    # Section 3: Usage
    doc.add_paragraph().add_run('3. USAGE AND APPLICATION').bold = True

    for note in result['usage_notes']:
        if not note.startswith("  "):
            doc.add_paragraph(note, style='List Bullet').runs[0].font.size = Pt(10)
        else:
            # Sub-bullet
            p = doc.add_paragraph(note.strip(), style='List Bullet 2')
            p.runs[0].font.size = Pt(9)


def load_data(*file_paths: str) -> list:
    """Load JSON data from files."""
    results = []
    for path in file_paths:
        try:
            with open(path, 'r', encoding='utf-8') as f:
                results.append(json.load(f))
        except Exception as e:
            print(f"Error loading {path}: {str(e)}")
            sys.exit(1)
    return results


def main():
    """Main function for standalone execution."""
    import argparse

    parser = argparse.ArgumentParser(
        description='Generate audit working paper for materiality calculations'
    )
    parser.add_argument(
        '--type',
        required=True,
        choices=['overall', 'planning', 'performance', 'triviality'],
        help='Type of materiality calculation'
    )
    parser.add_argument(
        '--data',
        required=True,
        help='Path to financial data JSON file'
    )
    parser.add_argument(
        '--result',
        required=True,
        help='Path to calculation result JSON file'
    )
    parser.add_argument(
        '--output',
        required=True,
        help='Output DOCX file path'
    )
    parser.add_argument(
        '--preparer',
        default='',
        help='Preparer name'
    )
    parser.add_argument(
        '--reviewer',
        default='',
        help='Reviewer name'
    )

    args = parser.parse_args()

    # Load data
    financial_data, calculation_result = load_data(args.data, args.result)

    # Generate working paper
    try:
        generate_materiality_workpaper(
            calculation_type=args.type,
            financial_data=financial_data,
            calculation_result=calculation_result,
            output_path=args.output,
            preparer_name=args.preparer,
            reviewer_name=args.reviewer
        )
    except Exception as e:
        print(f"Error generating working paper: {str(e)}")
        import traceback
        traceback.print_exc()
        sys.exit(1)


if __name__ == '__main__':
    main()
