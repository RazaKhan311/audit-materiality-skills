#!/usr/bin/env python3
"""
Performance Materiality Calculator

Calculates Performance Materiality per ISA 320.11
Typically 50-85% of Overall Materiality based on risk factors.

Author: Audit Materiality Skills
Version: 1.0.0
"""

import sys
import json
from typing import Dict, Any, List, Tuple


class PerformanceMaterialityCalculator:
    """Calculate performance materiality based on overall materiality and risk assessment."""

    # Performance materiality percentage ranges
    PM_RANGE = {
        'min': 0.50,  # 50% for high-risk situations
        'max': 0.85,  # 85% for low-risk situations
        'default': 0.75,  # 75% typical
    }

    def __init__(self, overall_materiality: float, financial_data: Dict[str, Any]):
        """
        Initialize calculator.

        Args:
            overall_materiality: Overall materiality amount
            financial_data: Financial and risk data
        """
        self.overall_materiality = overall_materiality
        self.data = financial_data
        self.risk_factors = []
        self.percentage = self.PM_RANGE['default']

    def assess_risk_factors(self) -> float:
        """
        Assess risk factors to determine appropriate PM percentage.

        Per ISA 320.A13, factors include:
        - Quality of control environment
        - Prior period misstatements
        - First-year engagement
        - Complexity of entity
        - Number of significant accounts/areas

        Returns:
            Recommended percentage (0.50 to 0.85)
        """
        # Start with default
        percentage = self.PM_RANGE['default']
        adjustments = []

        # Factor 1: Control Environment (ISA 320.A13)
        control_env = self.data.get('control_environment', 'Adequate')

        if control_env == 'Strong':
            adjustments.append({
                'factor': 'Strong control environment',
                'adjustment': +0.05,
                'reasoning': 'Well-designed and operating controls reduce risk of misstatement'
            })
        elif control_env == 'Weak':
            adjustments.append({
                'factor': 'Weak control environment',
                'adjustment': -0.10,
                'reasoning': 'Control deficiencies increase risk of undetected misstatements'
            })
        elif control_env == 'Adequate':
            adjustments.append({
                'factor': 'Adequate control environment',
                'adjustment': 0.00,
                'reasoning': 'Controls are operating but not exceptional'
            })

        # Factor 2: Prior Period Misstatements (ISA 320.A13)
        misstatement_history = self.data.get('misstatement_history', 'Few minor adjustments')

        if misstatement_history == 'None or very few minor':
            adjustments.append({
                'factor': 'Minimal prior period misstatements',
                'adjustment': +0.05,
                'reasoning': 'History of clean audits indicates lower aggregation risk'
            })
        elif misstatement_history == 'Multiple or material adjustments':
            adjustments.append({
                'factor': 'Multiple prior period misstatements',
                'adjustment': -0.10,
                'reasoning': 'History of misstatements increases aggregation risk'
            })
        elif misstatement_history == 'Few minor adjustments':
            adjustments.append({
                'factor': 'Few minor prior period adjustments',
                'adjustment': 0.00,
                'reasoning': 'Normal level of adjustments expected'
            })

        # Factor 3: First-Year Audit (ISA 320.A13)
        if self.data.get('first_year_audit', False):
            adjustments.append({
                'factor': 'First-year audit engagement',
                'adjustment': -0.10,
                'reasoning': 'Limited knowledge of entity increases risk of undetected misstatements'
            })

        # Factor 4: Entity Complexity/Industry Risk
        entity_type = self.data.get('entity_type', 'Private Company')

        if entity_type == 'Listed Company':
            adjustments.append({
                'factor': 'Listed company with higher user expectations',
                'adjustment': -0.05,
                'reasoning': 'Public interest entity requires more conservative approach'
            })
        elif entity_type == 'Financial Institution':
            adjustments.append({
                'factor': 'Financial institution (higher regulatory risk)',
                'adjustment': -0.05,
                'reasoning': 'Complex regulations and high stakeholder expectations'
            })

        # Factor 5: Number of Significant Areas
        # More areas = lower PM to allow for aggregation
        significant_areas = self.data.get('significant_areas_count', 5)

        if significant_areas > 8:
            adjustments.append({
                'factor': f'Many significant account areas ({significant_areas})',
                'adjustment': -0.05,
                'reasoning': 'Multiple areas increase aggregation risk'
            })
        elif significant_areas < 4:
            adjustments.append({
                'factor': f'Few significant account areas ({significant_areas})',
                'adjustment': +0.05,
                'reasoning': 'Limited areas reduce aggregation risk'
            })

        # Apply adjustments
        for adj in adjustments:
            percentage += adj['adjustment']
            self.risk_factors.append(adj)

        # Ensure within bounds
        percentage = max(self.PM_RANGE['min'], min(self.PM_RANGE['max'], percentage))

        return percentage

    def calculate(self, percentage: float = None) -> Dict[str, Any]:
        """
        Calculate performance materiality.

        Args:
            percentage: Override percentage (if None, calculates based on risk)

        Returns:
            Dictionary containing calculation results
        """
        if percentage is None:
            # Assess risks and determine percentage
            percentage = self.assess_risk_factors()
        else:
            # Validate provided percentage
            if not (self.PM_RANGE['min'] <= percentage <= self.PM_RANGE['max']):
                print(
                    f"Warning: Percentage {percentage:.0%} outside typical range "
                    f"({self.PM_RANGE['min']:.0%} - {self.PM_RANGE['max']:.0%})"
                )

        self.percentage = percentage

        # Calculate performance materiality
        performance_mat = self.overall_materiality * percentage

        # Round appropriately
        performance_mat = self._round_materiality(performance_mat)

        # Build result
        result = {
            'overall_materiality': self.overall_materiality,
            'performance_materiality': performance_mat,
            'percentage': {
                'applied': percentage,
                'display': f"{percentage * 100:.0f}%",
                'min': self.PM_RANGE['min'],
                'max': self.PM_RANGE['max'],
            },
            'risk_assessment': {
                'factors': self.risk_factors,
                'summary': self._generate_risk_summary(),
            },
            'display': f"PKR {performance_mat:,.0f}",
        }

        # Add ISA 320 compliance notes
        result['isa_320_compliance'] = {
            'paragraph': 'ISA 320.11',
            'requirement': (
                'The auditor shall determine performance materiality for purposes of '
                'assessing the risks of material misstatement and determining the nature, '
                'timing and extent of further audit procedures.'
            ),
            'paragraph_a12': (
                'Planning the audit solely to detect individually material misstatements '
                'overlooks the fact that the aggregate of individually immaterial '
                'misstatements may cause the financial statements to be materially misstated.'
            ),
            'paragraph_a13': (
                'Performance materiality determination involves professional judgment and is '
                'affected by the auditor\'s understanding of the entity and expectations in '
                'relation to misstatements in the current period.'
            ),
        }

        return result

    def _round_materiality(self, amount: float) -> float:
        """Round materiality to appropriate level based on magnitude."""
        if amount >= 10_000_000:
            return round(amount / 100_000) * 100_000
        elif amount >= 1_000_000:
            return round(amount / 10_000) * 10_000
        elif amount >= 100_000:
            return round(amount / 1_000) * 1_000
        elif amount >= 10_000:
            return round(amount / 500) * 500
        else:
            return round(amount / 100) * 100

    def _generate_risk_summary(self) -> str:
        """Generate summary of risk assessment."""
        if not self.risk_factors:
            return "No specific risk factors identified. Using default percentage."

        positive_factors = [f for f in self.risk_factors if f['adjustment'] > 0]
        negative_factors = [f for f in self.risk_factors if f['adjustment'] < 0]
        neutral_factors = [f for f in self.risk_factors if f['adjustment'] == 0]

        summary_parts = []

        if negative_factors:
            summary_parts.append(
                f"Risk-increasing factors ({len(negative_factors)}): "
                f"{', '.join(f['factor'] for f in negative_factors)}"
            )

        if positive_factors:
            summary_parts.append(
                f"Risk-reducing factors ({len(positive_factors)}): "
                f"{', '.join(f['factor'] for f in positive_factors)}"
            )

        if neutral_factors:
            summary_parts.append(
                f"Neutral factors ({len(neutral_factors)}): "
                f"{', '.join(f['factor'] for f in neutral_factors)}"
            )

        return "; ".join(summary_parts)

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
        lines.append("PERFORMANCE MATERIALITY CALCULATION")
        lines.append("=" * 70)

        if 'entity_name' in self.data:
            lines.append(f"Entity: {self.data.get('entity_name')}")
            lines.append(f"Year End: {self.data.get('year_end')}")
            lines.append("")

        lines.append("OVERALL MATERIALITY:")
        lines.append(f"  PKR {result['overall_materiality']:,.0f}")
        lines.append("")

        lines.append("RISK FACTOR ASSESSMENT:")
        if result['risk_assessment']['factors']:
            for factor in result['risk_assessment']['factors']:
                adj_sign = '+' if factor['adjustment'] >= 0 else ''
                lines.append(f"  • {factor['factor']}")
                lines.append(f"    Adjustment: {adj_sign}{factor['adjustment']*100:.0f}%")
                lines.append(f"    Reasoning: {factor['reasoning']}")
        else:
            lines.append("  No specific risk factors identified.")
        lines.append("")

        lines.append(f"Risk Assessment Summary:")
        lines.append(f"  {result['risk_assessment']['summary']}")
        lines.append("")

        lines.append("PERFORMANCE MATERIALITY:")
        lines.append(f"  Percentage of Overall Materiality: {result['percentage']['display']}")
        lines.append(f"  (ISA 320.A13 typical range: {result['percentage']['min']*100:.0f}% - {result['percentage']['max']*100:.0f}%)")
        lines.append(f"  Amount: PKR {result['performance_materiality']:,.0f}")
        lines.append("")

        lines.append("PURPOSE:")
        lines.append("  Performance materiality is used to:")
        lines.append("  1. Assess risks of material misstatement (ISA 320.11)")
        lines.append("  2. Determine nature, timing, and extent of audit procedures")
        lines.append("  3. Reduce aggregation risk to appropriately low level (ISA 320.A12)")
        lines.append("")

        lines.append("=" * 70)
        lines.append("Per ISA 320.11: Performance Materiality Determination")
        lines.append("Per ISA 320.A13: Factors affecting PM include control environment,")
        lines.append("                 prior misstatements, and entity understanding")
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
        description='Calculate Performance Materiality per ISA 320.11'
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
        '--percentage',
        type=float,
        help='Override percentage (50-85)'
    )
    parser.add_argument(
        '--output',
        default='performance_materiality.json',
        help='Output JSON file path'
    )

    args = parser.parse_args()

    # Convert percentage if provided
    percentage = args.percentage / 100 if args.percentage else None

    # Load data
    overall_mat, financial_data = load_data(
        args.overall_materiality,
        args.data
    )

    # Create calculator
    calculator = PerformanceMaterialityCalculator(overall_mat, financial_data)

    # Calculate performance materiality
    try:
        result = calculator.calculate(percentage=percentage)

        # Display summary
        print("\n" + calculator.generate_summary(result))

        # Save result
        save_result(result, args.output)

    except Exception as e:
        print(f"Error calculating performance materiality: {str(e)}")
        sys.exit(1)


if __name__ == '__main__':
    main()
