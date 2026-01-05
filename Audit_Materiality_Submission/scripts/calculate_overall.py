#!/usr/bin/env python3
"""
Overall Materiality Calculator

Calculates Overall Materiality (Financial Statement Materiality) per ISA 320.10
Supports multiple benchmarks and provides professional judgment guidance.

Author: Audit Materiality Skills
Version: 1.0.0
"""

import sys
import json
from pathlib import Path
from typing import Dict, Any, List, Tuple, Optional
from decimal import Decimal, ROUND_HALF_UP


class MaterialityCalculator:
    """Calculate overall materiality using various benchmarks per ISA 320."""

    # Benchmark percentages per ISA 320.A8
    BENCHMARK_RANGES = {
        'pbt': {'min': 0.03, 'max': 0.05, 'typical': 0.05, 'name': 'Profit Before Tax'},
        'revenue': {'min': 0.005, 'max': 0.01, 'typical': 0.005, 'name': 'Total Revenue'},
        'assets': {'min': 0.01, 'max': 0.02, 'typical': 0.01, 'name': 'Total Assets'},
        'gross_profit': {'min': 0.01, 'max': 0.02, 'typical': 0.015, 'name': 'Gross Profit'},
        'equity': {'min': 0.01, 'max': 0.02, 'typical': 0.015, 'name': 'Total Equity'},
    }

    def __init__(self, financial_data: Dict[str, Any]):
        """
        Initialize calculator with financial data.

        Args:
            financial_data: Dictionary containing financial figures
        """
        self.data = financial_data
        self.selected_benchmark = None
        self.selected_percentage = None
        self.calculated_materiality = None
        self.rationale = []

    def recommend_benchmark(self) -> Tuple[str, str]:
        """
        Recommend appropriate benchmark based on entity type and financial data.

        Returns:
            Tuple of (benchmark_key, rationale)
        """
        entity_type = self.data.get('entity_type', 'Other')
        pbt = self.data.get('pbt')
        revenue = self.data.get('revenue')
        assets = self.data.get('assets')

        # Entity type-based recommendations
        if entity_type == 'Financial Institution':
            return 'assets', 'Financial institutions typically use Total Assets as primary benchmark per ISA 320.A8'

        elif entity_type == 'Investment Fund':
            return 'assets', 'Investment funds typically use Total Assets or Net Asset Value as primary benchmark'

        elif entity_type == 'Not-for-Profit':
            if revenue:
                return 'revenue', 'Not-for-profit entities typically use Total Revenue/Donations as primary benchmark'
            else:
                return 'equity', 'Not-for-profit entities can use Net Assets when revenue data unavailable'

        # Profit-oriented entities
        elif entity_type in ['Listed Company', 'Private Company']:
            # Check if PBT is available and stable
            if pbt is not None:
                pbt_prior = self.data.get('pbt_prior')

                # Check for negative PBT
                if pbt < 0:
                    self.rationale.append(f"PBT is negative (PKR {pbt:,.0f}), unsuitable as benchmark")
                    if revenue:
                        return 'revenue', 'Revenue selected as PBT is negative (loss-making entity)'
                    elif assets:
                        return 'assets', 'Total Assets selected as PBT is negative and revenue unavailable'

                # Check for volatility (>30% change)
                if pbt_prior is not None and pbt_prior != 0:
                    change_pct = abs((pbt - pbt_prior) / pbt_prior)
                    if change_pct > 0.30:
                        self.rationale.append(f"PBT is volatile ({change_pct:.1%} change from prior year)")
                        if revenue:
                            return 'revenue', 'Revenue selected due to PBT volatility (>30% variance from prior year)'

                # PBT is positive and stable
                return 'pbt', 'Profit Before Tax is appropriate for profit-oriented entity with stable operations per ISA 320.A8'
            else:
                # No PBT available
                if revenue:
                    return 'revenue', 'Total Revenue selected as PBT not available'
                elif assets:
                    return 'assets', 'Total Assets selected as PBT and Revenue not available'

        # Default fallback
        if pbt and pbt > 0:
            return 'pbt', 'Profit Before Tax selected as default benchmark'
        elif revenue:
            return 'revenue', 'Total Revenue selected as default benchmark'
        elif assets:
            return 'assets', 'Total Assets selected as default benchmark'
        elif self.data.get('equity'):
            return 'equity', 'Total Equity selected as fallback benchmark'

        raise ValueError("No suitable benchmark found in financial data")

    def calculate_all_benchmarks(self) -> Dict[str, Dict[str, Any]]:
        """
        Calculate materiality using all available benchmarks.

        Returns:
            Dictionary with calculations for each benchmark
        """
        results = {}

        for benchmark_key, config in self.BENCHMARK_RANGES.items():
            value = self.data.get(benchmark_key)

            if value is not None and value != 0:
                # Use typical percentage
                percentage = config['typical']
                materiality = value * percentage

                # Round to appropriate level
                rounded_materiality = self._round_materiality(materiality)

                results[benchmark_key] = {
                    'name': config['name'],
                    'value': value,
                    'percentage': percentage,
                    'percentage_display': f"{percentage * 100:.1f}%",
                    'materiality': materiality,
                    'rounded_materiality': rounded_materiality,
                    'min_percentage': config['min'],
                    'max_percentage': config['max'],
                }

        return results

    def _round_materiality(self, amount: float) -> float:
        """
        Round materiality to appropriate level based on magnitude.

        Args:
            amount: Materiality amount to round

        Returns:
            Rounded materiality amount
        """
        if amount >= 10_000_000:  # >= 10 million
            # Round to nearest 100,000
            return round(amount / 100_000) * 100_000
        elif amount >= 1_000_000:  # >= 1 million
            # Round to nearest 10,000
            return round(amount / 10_000) * 10_000
        elif amount >= 100_000:  # >= 100,000
            # Round to nearest 1,000
            return round(amount / 1_000) * 1_000
        elif amount >= 10_000:  # >= 10,000
            # Round to nearest 500
            return round(amount / 500) * 500
        else:
            # Round to nearest 100
            return round(amount / 100) * 100

    def calculate(
        self,
        benchmark: Optional[str] = None,
        percentage: Optional[float] = None
    ) -> Dict[str, Any]:
        """
        Calculate overall materiality.

        Args:
            benchmark: Benchmark to use (if None, auto-recommended)
            percentage: Percentage to apply (if None, uses typical)

        Returns:
            Dictionary containing calculation results
        """
        # Auto-recommend benchmark if not provided
        if benchmark is None:
            benchmark, rationale = self.recommend_benchmark()
            self.rationale.append(rationale)
        else:
            if benchmark not in self.BENCHMARK_RANGES:
                raise ValueError(f"Invalid benchmark: {benchmark}")

        self.selected_benchmark = benchmark

        # Get benchmark value
        benchmark_value = self.data.get(benchmark)
        if benchmark_value is None:
            raise ValueError(f"Benchmark {benchmark} not found in financial data")

        # Determine percentage
        if percentage is None:
            percentage = self.BENCHMARK_RANGES[benchmark]['typical']
        else:
            # Validate percentage is within range
            min_pct = self.BENCHMARK_RANGES[benchmark]['min']
            max_pct = self.BENCHMARK_RANGES[benchmark]['max']
            if not (min_pct <= percentage <= max_pct):
                self.rationale.append(
                    f"Warning: Percentage {percentage:.1%} is outside typical range "
                    f"({min_pct:.1%} - {max_pct:.1%}) for {benchmark}"
                )

        self.selected_percentage = percentage

        # Calculate materiality
        materiality = benchmark_value * percentage
        rounded_materiality = self._round_materiality(materiality)

        self.calculated_materiality = rounded_materiality

        # Build result
        result = {
            'benchmark': {
                'key': benchmark,
                'name': self.BENCHMARK_RANGES[benchmark]['name'],
                'value': benchmark_value,
            },
            'percentage': {
                'applied': percentage,
                'display': f"{percentage * 100:.1f}%",
                'min': self.BENCHMARK_RANGES[benchmark]['min'],
                'max': self.BENCHMARK_RANGES[benchmark]['max'],
            },
            'materiality': {
                'calculated': materiality,
                'rounded': rounded_materiality,
                'display': f"PKR {rounded_materiality:,.0f}",
            },
            'rationale': self.rationale.copy(),
        }

        # Add prior year comparison if available
        prior_materiality = self.data.get('prior_year_materiality')
        if prior_materiality:
            change_amount = rounded_materiality - prior_materiality
            change_pct = (change_amount / prior_materiality) if prior_materiality != 0 else 0

            result['prior_year_comparison'] = {
                'prior_materiality': prior_materiality,
                'current_materiality': rounded_materiality,
                'change_amount': change_amount,
                'change_percentage': change_pct,
                'change_display': f"{change_pct:+.1%}",
            }

            # Add explanation for significant changes
            if abs(change_pct) > 0.20:  # >20% change
                self.rationale.append(
                    f"Materiality changed by {change_pct:+.1%} from prior year "
                    f"(PKR {prior_materiality:,.0f} to PKR {rounded_materiality:,.0f})"
                )

        # Add alternative benchmarks for comparison
        all_benchmarks = self.calculate_all_benchmarks()
        result['alternative_benchmarks'] = {
            k: v for k, v in all_benchmarks.items()
            if k != benchmark and v is not None
        }

        return result

    def generate_summary(self, result: Dict[str, Any]) -> str:
        """
        Generate human-readable summary of calculation.

        Args:
            result: Calculation result dictionary

        Returns:
            Formatted summary string
        """
        lines = []
        lines.append("=" * 70)
        lines.append("OVERALL MATERIALITY CALCULATION")
        lines.append("=" * 70)

        if 'entity_name' in self.data:
            lines.append(f"Entity: {self.data.get('entity_name')}")
            lines.append(f"Year End: {self.data.get('year_end')}")
            lines.append(f"Type: {self.data.get('entity_type')}")
            lines.append("")

        lines.append("BENCHMARK SELECTED:")
        lines.append(f"  {result['benchmark']['name']}")
        lines.append(f"  Amount: PKR {result['benchmark']['value']:,.0f}")
        lines.append(f"  Percentage Applied: {result['percentage']['display']}")
        lines.append(f"  (ISA 320.A8 range: {result['percentage']['min']*100:.1f}% - {result['percentage']['max']*100:.1f}%)")
        lines.append("")

        lines.append("OVERALL MATERIALITY:")
        lines.append(f"  PKR {result['materiality']['rounded']:,.0f}")
        lines.append("")

        if 'prior_year_comparison' in result:
            pyc = result['prior_year_comparison']
            lines.append("PRIOR YEAR COMPARISON:")
            lines.append(f"  Prior Year Materiality: PKR {pyc['prior_materiality']:,.0f}")
            lines.append(f"  Current Year Materiality: PKR {pyc['current_materiality']:,.0f}")
            lines.append(f"  Change: {pyc['change_display']} (PKR {pyc['change_amount']:+,.0f})")
            lines.append("")

        if result['alternative_benchmarks']:
            lines.append("ALTERNATIVE BENCHMARKS (For Comparison):")
            for alt_key, alt_data in result['alternative_benchmarks'].items():
                lines.append(f"  {alt_data['name']}: PKR {alt_data['rounded_materiality']:,.0f}")
                lines.append(f"    ({alt_data['percentage_display']} of PKR {alt_data['value']:,.0f})")
            lines.append("")

        if result['rationale']:
            lines.append("RATIONALE:")
            for i, reason in enumerate(result['rationale'], 1):
                lines.append(f"  {i}. {reason}")
            lines.append("")

        lines.append("=" * 70)
        lines.append("Per ISA 320.10: Materiality for Financial Statements as a Whole")
        lines.append("Per ISA 320.14: This determination must be documented in audit file")
        lines.append("=" * 70)

        return "\n".join(lines)


def load_financial_data(file_path: str) -> Dict[str, Any]:
    """Load financial data from JSON file."""
    try:
        with open(file_path, 'r', encoding='utf-8') as f:
            return json.load(f)
    except Exception as e:
        print(f"Error loading financial data: {str(e)}")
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
        description='Calculate Overall Materiality per ISA 320'
    )
    parser.add_argument(
        '--data',
        required=True,
        help='Path to financial data JSON file'
    )
    parser.add_argument(
        '--benchmark',
        choices=['pbt', 'revenue', 'assets', 'gross_profit', 'equity'],
        help='Benchmark to use (auto-recommended if not specified)'
    )
    parser.add_argument(
        '--percentage',
        type=float,
        help='Percentage to apply (uses typical if not specified)'
    )
    parser.add_argument(
        '--output',
        default='overall_materiality.json',
        help='Output JSON file path'
    )

    args = parser.parse_args()

    # Load financial data
    financial_data = load_financial_data(args.data)

    # Create calculator
    calculator = MaterialityCalculator(financial_data)

    # Calculate materiality
    try:
        result = calculator.calculate(
            benchmark=args.benchmark,
            percentage=args.percentage
        )

        # Display summary
        print("\n" + calculator.generate_summary(result))

        # Save result
        save_result(result, args.output)

    except Exception as e:
        print(f"Error calculating materiality: {str(e)}")
        sys.exit(1)


if __name__ == '__main__':
    main()
