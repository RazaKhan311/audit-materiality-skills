#!/usr/bin/env python3
"""
Clearly Trivial Threshold Calculator

Calculates the Clearly Trivial Threshold per ISA 450.A2
Typically 3-5% of Overall Materiality

Author: Audit Materiality Skills
Version: 1.0.0
"""

import sys
import json
from typing import Dict, Any


class TrivialityCalculator:
    """Calculate clearly trivial threshold per ISA 450."""

    # Typical percentage range for triviality
    TRIVIALITY_RANGE = {
        'min': 0.03,  # 3% of overall materiality
        'max': 0.05,  # 5% of overall materiality
        'default': 0.05,  # 5% typical
    }

    def __init__(
        self,
        overall_materiality: float,
        performance_materiality: float,
        financial_data: Dict[str, Any]
    ):
        """
        Initialize calculator.

        Args:
            overall_materiality: Overall materiality amount
            performance_materiality: Performance materiality amount
            financial_data: Financial and entity data
        """
        self.overall_materiality = overall_materiality
        self.performance_materiality = performance_materiality
        self.data = financial_data

    def calculate(self, percentage: float = None) -> Dict[str, Any]:
        """
        Calculate clearly trivial threshold.

        Args:
            percentage: Override percentage (if None, uses 5%)

        Returns:
            Dictionary containing calculation results
        """
        if percentage is None:
            percentage = self.TRIVIALITY_RANGE['default']
        else:
            # Validate percentage
            if not (self.TRIVIALITY_RANGE['min'] <= percentage <= self.TRIVIALITY_RANGE['max']):
                print(
                    f"Warning: Percentage {percentage:.1%} outside typical range "
                    f"({self.TRIVIALITY_RANGE['min']:.1%} - {self.TRIVIALITY_RANGE['max']:.1%})"
                )

        # Calculate triviality threshold
        triviality = self.overall_materiality * percentage

        # Round appropriately
        triviality = self._round_amount(triviality)

        # Build result
        result = {
            'overall_materiality': self.overall_materiality,
            'performance_materiality': self.performance_materiality,
            'triviality_threshold': triviality,
            'percentage': {
                'applied': percentage,
                'display': f"{percentage * 100:.0f}%",
                'min': self.TRIVIALITY_RANGE['min'],
                'max': self.TRIVIALITY_RANGE['max'],
            },
            'display': f"PKR {triviality:,.0f}",
            'comparison': {
                'vs_overall': f"{(triviality / self.overall_materiality) * 100:.1f}%",
                'vs_performance': f"{(triviality / self.performance_materiality) * 100:.1f}%",
            },
        }

        # Add ISA 450 guidance
        result['isa_450_guidance'] = {
            'paragraph': 'ISA 450.A2',
            'definition': (
                'The auditor may designate an amount below which misstatements would be '
                'clearly trivial and would not need to be accumulated because the auditor '
                'expects that the accumulation of such amounts clearly would not have a '
                'material effect on the financial statements.'
            ),
            'clarification': (
                '"Clearly trivial" is not another expression for "not material." Matters that '
                'are clearly trivial will be of a wholly different (smaller) order of magnitude '
                'than materiality determined in accordance with ISA 320, and will be matters '
                'that are clearly inconsequential, whether taken individually or in aggregate '
                'and whether judged by any criteria of size, nature or circumstances.'
            ),
            'when_in_doubt': (
                'When there is any uncertainty about whether one or more items are clearly '
                'trivial, the matter is considered not to be clearly trivial.'
            ),
        }

        # Add usage notes
        result['usage_notes'] = [
            "Misstatements below this threshold need not be accumulated in the summary of unadjusted differences",
            "However, items below the threshold should still be accumulated if they:",
            "  • Indicate a systemic error or control deficiency",
            "  • Affect compliance with loan covenants",
            "  • Affect regulatory capital requirements",
            "  • Change a loss to profit or vice versa",
            "  • Affect trend in earnings",
            "All misstatements, regardless of size, should still be communicated to management",
        ]

        return result

    def _round_amount(self, amount: float) -> float:
        """Round amount to appropriate level based on magnitude."""
        if amount >= 1_000_000:
            return round(amount / 10_000) * 10_000
        elif amount >= 100_000:
            return round(amount / 1_000) * 1_000
        elif amount >= 10_000:
            return round(amount / 500) * 500
        elif amount >= 1_000:
            return round(amount / 100) * 100
        else:
            return round(amount / 10) * 10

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
        lines.append("CLEARLY TRIVIAL THRESHOLD CALCULATION")
        lines.append("=" * 70)

        if 'entity_name' in self.data:
            lines.append(f"Entity: {self.data.get('entity_name')}")
            lines.append(f"Year End: {self.data.get('year_end')}")
            lines.append("")

        lines.append("MATERIALITY LEVELS:")
        lines.append(f"  Overall Materiality: PKR {result['overall_materiality']:,.0f}")
        lines.append(f"  Performance Materiality: PKR {result['performance_materiality']:,.0f}")
        lines.append("")

        lines.append("CLEARLY TRIVIAL THRESHOLD:")
        lines.append(f"  Percentage of Overall Materiality: {result['percentage']['display']}")
        lines.append(f"  (ISA 450.A2 typical range: {result['percentage']['min']*100:.0f}% - {result['percentage']['max']*100:.0f}%)")
        lines.append(f"  Amount: PKR {result['triviality_threshold']:,.0f}")
        lines.append("")

        lines.append("COMPARISON:")
        lines.append(f"  As % of Overall Materiality: {result['comparison']['vs_overall']}")
        lines.append(f"  As % of Performance Materiality: {result['comparison']['vs_performance']}")
        lines.append("")

        lines.append("DEFINITION (ISA 450.A2):")
        lines.append(f"  {result['isa_450_guidance']['definition']}")
        lines.append("")

        lines.append("IMPORTANT CLARIFICATION:")
        lines.append(f"  {result['isa_450_guidance']['clarification']}")
        lines.append("")

        lines.append("USAGE:")
        for note in result['usage_notes']:
            if note.startswith("  "):
                lines.append(f"  {note}")
            else:
                lines.append(f"  • {note}")
        lines.append("")

        lines.append("=" * 70)
        lines.append("Per ISA 450.A2: Clearly Trivial Threshold")
        lines.append("Per ISA 450.A3: Misstatements below this threshold need not be")
        lines.append("                accumulated, but should still be reported to management")
        lines.append("=" * 70)

        return "\n".join(lines)


def load_data(
    overall_mat_file: str,
    performance_mat_file: str,
    financial_data_file: str
) -> tuple:
    """Load materiality levels and financial data."""
    try:
        # Load overall materiality
        with open(overall_mat_file, 'r', encoding='utf-8') as f:
            overall_result = json.load(f)
            overall_mat = overall_result['materiality']['rounded']

        # Load performance materiality
        with open(performance_mat_file, 'r', encoding='utf-8') as f:
            performance_result = json.load(f)
            performance_mat = performance_result['performance_materiality']

        # Load financial data
        with open(financial_data_file, 'r', encoding='utf-8') as f:
            financial_data = json.load(f)

        return overall_mat, performance_mat, financial_data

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
        description='Calculate Clearly Trivial Threshold per ISA 450'
    )
    parser.add_argument(
        '--overall-materiality',
        required=True,
        help='Path to overall materiality JSON file'
    )
    parser.add_argument(
        '--performance-materiality',
        required=True,
        help='Path to performance materiality JSON file'
    )
    parser.add_argument(
        '--data',
        required=True,
        help='Path to financial data JSON file'
    )
    parser.add_argument(
        '--percentage',
        type=float,
        help='Override percentage (3-5)'
    )
    parser.add_argument(
        '--output',
        default='triviality_threshold.json',
        help='Output JSON file path'
    )

    args = parser.parse_args()

    # Convert percentage if provided
    percentage = args.percentage / 100 if args.percentage else None

    # Load data
    overall_mat, performance_mat, financial_data = load_data(
        args.overall_materiality,
        args.performance_materiality,
        args.data
    )

    # Create calculator
    calculator = TrivialityCalculator(overall_mat, performance_mat, financial_data)

    # Calculate triviality threshold
    try:
        result = calculator.calculate(percentage=percentage)

        # Display summary
        print("\n" + calculator.generate_summary(result))

        # Save result
        save_result(result, args.output)

    except Exception as e:
        print(f"Error calculating triviality threshold: {str(e)}")
        sys.exit(1)


if __name__ == '__main__':
    main()
