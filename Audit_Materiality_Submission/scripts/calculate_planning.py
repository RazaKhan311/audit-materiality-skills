#!/usr/bin/env python3
"""
Planning Materiality Calculator

Calculates Planning Materiality per ISA 320
Typically equals Overall Materiality but may be adjusted for specific risks.

Author: Audit Materiality Skills
Version: 1.0.0
"""

import sys
import json
from typing import Dict, Any, List


class PlanningMaterialityCalculator:
    """Calculate planning materiality based on overall materiality and risk factors."""

    def __init__(self, overall_materiality: float, financial_data: Dict[str, Any]):
        """
        Initialize calculator.

        Args:
            overall_materiality: Overall materiality amount
            financial_data: Financial and risk data
        """
        self.overall_materiality = overall_materiality
        self.data = financial_data
        self.adjustments = []
        self.planning_materiality = overall_materiality  # Default: same as overall

    def calculate(self) -> Dict[str, Any]:
        """
        Calculate planning materiality.

        In most cases, planning materiality equals overall materiality.
        Adjustments may be made for:
        - Known specific risks
        - First-year audit considerations
        - Significant changes in entity circumstances

        Returns:
            Dictionary containing calculation results
        """
        # Start with overall materiality
        planning_mat = self.overall_materiality

        # Check for adjustment factors
        adjustment_factor = 1.0
        rationale = []

        # First-year audit
        if self.data.get('first_year_audit'):
            rationale.append(
                "Note: First-year audit. Consider whether planning materiality should be "
                "reduced due to limited knowledge of the entity. However, ISA 320 typically "
                "uses performance materiality for this purpose."
            )

        # Significant risks identified
        if self.data.get('significant_risks'):
            rationale.append(
                "Significant risks identified. Performance materiality (not planning materiality) "
                "will be used to address these risks per ISA 320.11."
            )

        # Control environment
        control_env = self.data.get('control_environment', 'Adequate')
        if control_env == 'Weak':
            rationale.append(
                "Weak control environment noted. This affects performance materiality rather "
                "than planning materiality per ISA 320.A13."
            )

        # Special circumstances that might affect planning materiality
        if self.data.get('regulatory_focus_areas'):
            rationale.append(
                "Regulatory focus areas identified. Consider setting lower materiality levels "
                "for specific classes of transactions per ISA 320.10(b)."
            )

        # Apply adjustment if any
        planning_mat = self.overall_materiality * adjustment_factor
        self.planning_materiality = planning_mat

        # Build result
        result = {
            'overall_materiality': self.overall_materiality,
            'planning_materiality': planning_mat,
            'adjustment_factor': adjustment_factor,
            'equals_overall': (adjustment_factor == 1.0),
            'rationale': rationale if rationale else [
                "Planning materiality equals overall materiality. Per ISA 320, planning "
                "materiality is typically the same as overall materiality for the financial "
                "statements as a whole. Performance materiality is used to address risks."
            ],
            'display': f"PKR {planning_mat:,.0f}",
        }

        # Add note about class-level materiality if applicable
        if self.data.get('entity_type') == 'Listed Company':
            result['class_level_note'] = (
                "For listed companies, consider whether lower materiality levels are needed "
                "for specific classes of transactions, account balances, or disclosures per "
                "ISA 320.10. Examples: Related party transactions, directors' remuneration, "
                "segment reporting."
            )

        return result

    def generate_summary(self, result: Dict[str, Any]) -> str:
        """
        Generate human-readable summary.

        Args:
            result: Calculation result dictionary

        Returns:
            Formatted summary string
        """
        lines = []
        lines.append("=" * 70)
        lines.append("PLANNING MATERIALITY CALCULATION")
        lines.append("=" * 70)

        if 'entity_name' in self.data:
            lines.append(f"Entity: {self.data.get('entity_name')}")
            lines.append(f"Year End: {self.data.get('year_end')}")
            lines.append("")

        lines.append("OVERALL MATERIALITY:")
        lines.append(f"  PKR {result['overall_materiality']:,.0f}")
        lines.append("")

        lines.append("PLANNING MATERIALITY:")
        lines.append(f"  PKR {result['planning_materiality']:,.0f}")
        lines.append("")

        if result['equals_overall']:
            lines.append("Planning materiality EQUALS overall materiality.")
        else:
            lines.append(f"Adjustment factor applied: {result['adjustment_factor']:.2f}")
        lines.append("")

        lines.append("RATIONALE:")
        for i, reason in enumerate(result['rationale'], 1):
            lines.append(f"  {i}. {reason}")
        lines.append("")

        if 'class_level_note' in result:
            lines.append("CLASS-LEVEL MATERIALITY CONSIDERATION:")
            lines.append(f"  {result['class_level_note']}")
            lines.append("")

        lines.append("=" * 70)
        lines.append("Per ISA 320.10: Materiality for Financial Statements as a Whole")
        lines.append("Note: Performance materiality (ISA 320.11) is used to address")
        lines.append("      aggregation risk and specific risk factors.")
        lines.append("=" * 70)

        return "\n".join(lines)


def load_data(overall_mat_file: str, financial_data_file: str) -> tuple:
    """Load overall materiality and financial data."""
    try:
        # Load overall materiality result
        with open(overall_mat_file, 'r', encoding='utf-8') as f:
            overall_result = json.load(f)
            overall_mat = overall_result['materiality']['rounded']

        # Load financial data
        with open(financial_data_file, 'r', encoding='utf-8') as f:
            financial_data = json.load(f)

        return overall_mat, financial_data

    except Exception as e:
        print(f"Error loading data: {str(e)}")
        sys.exit(1)


def save_result(result: Dict[str, Any], output_path: str) -> None:
    """Save calculation result to JSON file."""
    try:
        with open(output_path, 'w', encoding='utf-8') as f:
            json.dump(result, f, indent=2, default=str)
        print(f"\nResults saved to: {output_path}")
    except Exception as e:
        print(f"Error saving results: {str(e)}")


def main():
    """Main function for standalone execution."""
    import argparse

    parser = argparse.ArgumentParser(
        description='Calculate Planning Materiality per ISA 320'
    )
    parser.add_argument(
        '--overall-materiality',
        required=True,
        help='Path to overall materiality JSON file'
    )
    parser.add_argument(
        '--data',
        required=True,
        help='Path to financial data JSON file'
    )
    parser.add_argument(
        '--output',
        default='planning_materiality.json',
        help='Output JSON file path'
    )

    args = parser.parse_args()

    # Load data
    overall_mat, financial_data = load_data(
        args.overall_materiality,
        args.data
    )

    # Create calculator
    calculator = PlanningMaterialityCalculator(overall_mat, financial_data)

    # Calculate planning materiality
    try:
        result = calculator.calculate()

        # Display summary
        print("\n" + calculator.generate_summary(result))

        # Save result
        save_result(result, args.output)

    except Exception as e:
        print(f"Error calculating planning materiality: {str(e)}")
        sys.exit(1)


if __name__ == '__main__':
    main()
