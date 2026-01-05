---
name: overall-materiality
description: Calculate Overall Materiality (Financial Statement Materiality) per ISA 320.10. Supports multiple benchmarks (PBT, Revenue, Assets, Gross Profit, Equity) with auto-recommendation based on entity type. Generates ISA 320 compliant working papers in DOCX format ready for audit files. Replaces manual 15-20 min calculation with automated 2-3 min process.
tags:
  - audit
  - materiality
  - ISA-320
  - ICAP
  - financial-statements
version: 1.0.0
author: Raza (Audit Materiality Skills)
---

# Overall Materiality Calculation Skill

## Purpose

This skill automates the calculation of **Overall Materiality** (also known as Financial Statement Materiality) per ISA 320.10. It replaces the manual process of:
- Reviewing financial statements
- Selecting appropriate benchmarks
- Calculating materiality with professional judgment
- Documenting rationale per ISA 320.14
- Creating ICAP-compliant working papers

**Time Saved**: From 15-20 minutes manual work to 2-3 minutes automated process.

## When to Use This Skill

Use this skill when you need to:
- Determine materiality for an audit engagement during planning phase
- Calculate overall materiality for financial statements as a whole
- Document benchmark selection and rationale per ISA 320
- Generate audit working papers compliant with ICAP standards
- Compare multiple benchmark options

## How It Works

### Step 1: Gather Financial Data

The skill accepts input in three ways:

**Option A: File Upload**
- Upload Excel (.xlsx), CSV, or PDF with financial statements
- The skill will parse key figures automatically

**Option B: Manual Entry**
- Interactive prompts guide you through entering:
  - Entity name and year-end date
  - Entity type (Listed, Private, NFP, Financial Institution, etc.)
  - Key financial figures (PBT, Revenue, Assets, Gross Profit, Equity)
  - Prior year data (optional, for comparison)
  - Control environment and risk factors

**Option C: Use Existing JSON**
- If you've already created financial_data.json from a previous run

### Step 2: Benchmark Selection

The skill automatically recommends the most appropriate benchmark based on:
- Entity type and industry
- Benchmark stability and availability
- ISA 320.A8 guidance
- Professional judgment factors

Benchmarks supported:
- **Profit Before Tax**: 5% (3-5% range) - for stable, profit-oriented entities
- **Total Revenue**: 0.5% (0.5-1% range) - for volatile profit or low-margin businesses
- **Total Assets**: 1% (1-2% range) - for asset-based entities (banks, funds)
- **Gross Profit**: 1.5% (1-2% range) - for manufacturing with stable GP
- **Total Equity**: 1.5% (1-2% range) - for not-for-profit entities

### Step 3: Calculation and Documentation

The skill:
1. Calculates materiality using selected benchmark and percentage
2. Rounds to appropriate level based on magnitude
3. Compares with prior year (if available)
4. Shows alternative benchmark calculations
5. Generates comprehensive rationale

### Step 4: Working Paper Generation

Creates a professional audit working paper in DOCX format including:
- Client name, year-end, working paper reference (PL-03.1)
- Benchmark selection with full rationale
- Calculation details showing amounts and percentages
- Prior year comparison (if applicable)
- ISA 320 compliance documentation
- Preparer and reviewer sign-off sections

## Usage Instructions for Claude

When this skill is invoked, follow these steps:

### 1. Determine Input Method

Ask the user:
```
"How would you like to provide financial data?
1. Upload file (Excel, CSV, or PDF)
2. Manual entry (interactive prompts)
3. Use existing financial_data.json file

Please select an option (1-3):"
```

### 2. Parse/Collect Financial Data

**If Option 1 (File Upload):**
```bash
python3 ~/.claude/skills/audit-materiality/scripts/parse_financials.py \
  --file "<file_path>" \
  --output financial_data.json
```

**If Option 2 (Manual Entry):**
```bash
python3 ~/.claude/skills/audit-materiality/scripts/parse_financials.py \
  --interactive \
  --output financial_data.json
```

**If Option 3:**
Verify financial_data.json exists in current directory.

### 3. Calculate Overall Materiality

```bash
python3 ~/.claude/skills/audit-materiality/scripts/calculate_overall.py \
  --data financial_data.json \
  --output overall_materiality.json
```

**Optional Parameters:**
- `--benchmark <pbt|revenue|assets|gross_profit|equity>` - Override auto-recommendation
- `--percentage <0.03-0.05>` - Override typical percentage

### 4. Display Results

After calculation, show the user:
- Selected benchmark and rationale
- Calculated overall materiality amount
- Comparison with alternative benchmarks
- Prior year comparison (if applicable)

### 5. Generate Working Paper

Ask the user:
```
"Would you like to generate the working paper (DOCX)? (y/n)"

"Please provide:
- Preparer name:
- Reviewer name:"
```

Then execute:
```bash
python3 ~/.claude/skills/audit-materiality/scripts/generate_workpaper.py \
  --type overall \
  --data financial_data.json \
  --result overall_materiality.json \
  --output "Overall_Materiality_WP.docx" \
  --preparer "<preparer_name>" \
  --reviewer "<reviewer_name>"
```

### 6. Final Summary

Provide the user with:
- Overall Materiality amount in bold: **PKR X,XXX,XXX**
- File locations of JSON results and DOCX working paper
- Next steps: "You can now proceed with planning materiality or performance materiality calculations"

## Example Interaction

**User**: "Calculate overall materiality for ABC Manufacturing Ltd"

**Claude**:
```
I'll help you calculate Overall Materiality per ISA 320.10.

How would you like to provide financial data?
1. Upload file (Excel, CSV, or PDF)
2. Manual entry (interactive prompts)
3. Use existing financial_data.json file

Please select an option (1-3):
```

**User**: "2"

**Claude**: [Runs parse_financials.py with --interactive]

[After data entry completes]

**Claude**:
```
Financial data collected successfully!

Now calculating overall materiality...
```

[Runs calculate_overall.py]

**Claude**:
```
OVERALL MATERIALITY CALCULATION COMPLETE
======================================

Entity: ABC Manufacturing Ltd
Year End: December 31, 2024

BENCHMARK SELECTED: Profit Before Tax
  Amount: PKR 15,000,000
  Percentage: 5%
  Rationale: Profit Before Tax is appropriate for profit-oriented entity with stable operations per ISA 320.A8

OVERALL MATERIALITY: PKR 750,000

Alternative benchmarks for comparison:
  • Total Revenue (0.5%): PKR 1,250,000
  • Total Assets (1%): PKR 1,800,000
  • Gross Profit (1.5%): PKR 675,000

Prior Year Comparison:
  • Prior Year: PKR 600,000
  • Change: +25% (PKR +150,000)

Would you like to generate the working paper (DOCX)? (y/n)
```

**User**: "y, preparer: Raza Ahmed, reviewer: Senior Manager"

**Claude**: [Generates working paper]

```
Working paper generated: Overall_Materiality_WP.docx

SUMMARY
=======
Overall Materiality: PKR 750,000

Files created:
  • financial_data.json - Input data
  • overall_materiality.json - Calculation results
  • Overall_Materiality_WP.docx - Audit working paper

Next Steps:
You can now proceed with:
  • Planning materiality calculation (typically equals overall materiality)
  • Performance materiality calculation (50-85% of overall)
  • Triviality threshold calculation (3-5% of overall)
```

## Technical Requirements

### Python Dependencies

The following packages are required (install with pip if missing):
```bash
pip install openpyxl  # For Excel file parsing
pip install PyPDF2    # For PDF file parsing (optional)
pip install python-docx  # For working paper generation
```

### File Structure

```
~/.claude/skills/audit-materiality/
├── overall-materiality/
│   └── SKILL.md (this file)
├── scripts/
│   ├── parse_financials.py
│   ├── calculate_overall.py
│   └── generate_workpaper.py
└── references/
    ├── isa_320_guidance.md
    ├── icap_guidance.md
    └── benchmark_selection.md
```

## ISA 320 Compliance

This skill ensures compliance with:
- **ISA 320.10**: Determination of materiality for financial statements as a whole
- **ISA 320.14(a)**: Documentation of materiality amounts and factors considered
- **ISA 320.A3**: Exercise of professional judgment in materiality determination
- **ISA 320.A8**: Appropriate benchmarks and percentages per ISA guidance

## ICAP Practice Manual Compliance

Working papers generated follow:
- ICAP Audit Practice Manual (Revised 2012) format
- Proper working paper referencing (PL-03.1)
- Preparer and reviewer sign-off sections
- Cross-references to financial statements
- Professional presentation suitable for engagement file

## Quality Control Points

The skill helps ensure:
- ✅ Appropriate benchmark selection documented
- ✅ Percentage applied within ISA 320.A8 ranges
- ✅ Professional judgment factors documented
- ✅ Prior year comparison included (when available)
- ✅ Alternative benchmarks considered
- ✅ Calculation mathematically correct
- ✅ Working paper ready for supervisor review
- ✅ ISA 320 compliance demonstrated

## Limitations

- PDF parsing is basic; recommend Excel/CSV or manual entry for best results
- Requires professional judgment for unusual entity types or circumstances
- Does not replace auditor's responsibility for professional judgment
- Working papers should be reviewed by engagement partner before finalization

## Support and Documentation

For detailed guidance on benchmark selection, refer to:
- `~/.claude/skills/audit-materiality/references/isa_320_guidance.md`
- `~/.claude/skills/audit-materiality/references/icap_guidance.md`
- `~/.claude/skills/audit-materiality/references/benchmark_selection.md`

---

**End of Skill Definition**
