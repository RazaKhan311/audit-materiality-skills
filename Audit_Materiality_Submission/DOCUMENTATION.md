# Audit Materiality Skills - Project README

## Project Overview

**Project Name**: Audit Materiality Calculation Skills
**Author**: Raza (ICAP Audit Trainee)
**Version**: 1.0.0
**Date**: January 2026
**Purpose**: University Assignment (A1: Extract Your Human Job Into Skills)

This project converts manual audit materiality calculations into 4 automated, reusable Skills for Claude Code, dramatically reducing calculation time while improving consistency and ISA 320/450 compliance.

## What This Project Replaces

### Manual Process (Before)
**Time**: 30-60 minutes per audit engagement

Manual steps:
1. Review client financial statements (5-10 min)
2. Select appropriate benchmark based on entity type and professional judgment (5-10 min)
3. Calculate overall materiality manually (3-5 min)
4. Determine planning materiality (2-3 min)
5. Assess risk factors for performance materiality (5-10 min)
6. Calculate performance materiality and triviality threshold (3-5 min)
7. Document rationale and prepare working papers in Word (10-15 min)
8. Review calculations for errors and compliance (5-10 min)

**Total Time**: 30-60 minutes
**Error Risk**: Medium (manual calculation errors, inconsistent documentation)
**Compliance Risk**: Medium (inconsistent rationale, missing ISA requirements)

### Automated Process (After)
**Time**: 5-10 minutes per audit engagement

Automated steps:
1. Run overall-materiality skill with financial data (2-3 min)
2. Run planning-materiality skill (1 min)
3. Run performance-materiality skill with risk data (2-3 min)
4. Run triviality-threshold skill (1 min)
5. Review generated working papers (2-3 min)

**Total Time**: 5-10 minutes
**Error Risk**: Very Low (automated calculations, validated formulas)
**Compliance Risk**: Very Low (ISA 320/450 compliance built-in)

## The 4 Skills

### 1. overall-materiality

**Purpose**: Calculate Overall Materiality (Financial Statement Materiality) per ISA 320.10

**What it replaces**:
- Manual benchmark selection (5-10 min)
- Manual calculation and rounding (3-5 min)
- Working paper preparation (5-10 min)

**How to use**:
```
User: "Calculate overall materiality for ABC Manufacturing Ltd"
Claude: [Invokes overall-materiality skill]
```

**Key Features**:
- Auto-recommends appropriate benchmark based on entity type
- Supports 5 benchmarks: PBT, Revenue, Assets, Gross Profit, Equity
- Compares with prior year materiality
- Shows alternative benchmark options
- Generates ISA 320 compliant working paper (DOCX)

**Time Saved**: 15-20 min → 2-3 min

### 2. planning-materiality

**Purpose**: Calculate Planning Materiality per ISA 320.10

**What it replaces**:
- Manual determination if planning = overall (2-3 min)
- Documentation of rationale (3-5 min)
- Working paper preparation (3-5 min)

**How to use**:
```
User: "Calculate planning materiality"
Claude: [Invokes planning-materiality skill]
```

**Key Features**:
- Determines if planning materiality should equal overall
- Documents rationale for any adjustments
- Notes class-level materiality considerations
- Generates working paper (DOCX)

**Time Saved**: 5-10 min → 1-2 min

### 3. performance-materiality

**Purpose**: Calculate Performance Materiality per ISA 320.11

**What it replaces**:
- Manual risk factor assessment (5-10 min)
- Determining appropriate percentage (3-5 min)
- Documenting professional judgment (3-5 min)
- Working paper preparation (3-5 min)

**How to use**:
```
User: "Calculate performance materiality"
Claude: [Invokes performance-materiality skill]
```

**Key Features**:
- Automatically assesses 5 key risk factors per ISA 320.A13:
  - Control environment quality
  - Prior period misstatements
  - First-year audit status
  - Entity complexity/type
  - Number of significant areas
- Determines PM percentage (50-85% range)
- Documents risk assessment and rationale
- Generates working paper (DOCX)

**Time Saved**: 10-15 min → 3-5 min

### 4. triviality-threshold

**Purpose**: Calculate Clearly Trivial Threshold per ISA 450.A2

**What it replaces**:
- Manual calculation (1-2 min)
- Documentation of usage guidance (2-3 min)
- Working paper preparation (2-3 min)

**How to use**:
```
User: "Calculate triviality threshold"
Claude: [Invokes triviality-threshold skill]
```

**Key Features**:
- Calculates threshold (typically 5% of overall materiality)
- Provides clear ISA 450.A2 definition
- Documents when to accumulate vs. not accumulate
- Lists exceptions (systemic errors, covenant impacts, etc.)
- Generates working paper (DOCX)

**Time Saved**: 5 min → 1-2 min

## Project Structure

```
~/.claude/skills/audit-materiality/
├── README.md (this file)
│
├── overall-materiality/
│   └── SKILL.md
│
├── planning-materiality/
│   └── SKILL.md
│
├── performance-materiality/
│   └── SKILL.md
│
├── triviality-threshold/
│   └── SKILL.md
│
├── scripts/
│   ├── parse_financials.py       # Parse Excel/CSV/PDF or manual entry
│   ├── calculate_overall.py      # Overall materiality calculation
│   ├── calculate_planning.py     # Planning materiality calculation
│   ├── calculate_performance.py  # Performance materiality calculation
│   ├── calculate_triviality.py   # Triviality threshold calculation
│   └── generate_workpaper.py     # DOCX working paper generation
│
├── references/
│   ├── isa_320_guidance.md       # ISA 320 detailed guidance
│   ├── icap_guidance.md          # ICAP Practice Manual guidance
│   └── benchmark_selection.md    # Benchmark selection framework
│
└── assets/
    └── (working paper templates if needed)
```

## Installation and Setup

### 1. Verify Skills Directory

Skills are located at:
```
~/.claude/skills/audit-materiality/
```

### 2. Install Python Dependencies

```bash
pip install openpyxl      # For Excel parsing
pip install PyPDF2        # For PDF parsing (optional)
pip install python-docx   # For working paper generation
```

### 3. Verify Installation

```bash
# Check if scripts are executable
ls -l ~/.claude/skills/audit-materiality/scripts/

# Test parse script
python3 ~/.claude/skills/audit-materiality/scripts/parse_financials.py --help
```

### 4. Make Scripts Executable (Optional)

```bash
chmod +x ~/.claude/skills/audit-materiality/scripts/*.py
```

## Usage Workflow

### Complete Materiality Determination Process

**Step 1: Prepare Financial Data**

Option A - Upload file:
```
User: "I have ABC Manufacturing's financial statements in Excel"
Claude: [Parses Excel file using parse_financials.py]
```

Option B - Manual entry:
```
User: "Calculate overall materiality for ABC Manufacturing"
Claude: [Prompts for manual entry]
```

**Step 2: Calculate Overall Materiality**
```
User: "Calculate overall materiality"
Claude: [Invokes overall-materiality skill]
Result: PKR 750,000
```

**Step 3: Calculate Planning Materiality**
```
User: "Calculate planning materiality"
Claude: [Invokes planning-materiality skill]
Result: PKR 750,000 (equals overall)
```

**Step 4: Calculate Performance Materiality**
```
User: "Calculate performance materiality"
Claude: [Invokes performance-materiality skill with risk assessment]
Result: PKR 560,000 (75% of overall)
```

**Step 5: Calculate Triviality Threshold**
```
User: "Calculate triviality threshold"
Claude: [Invokes triviality-threshold skill]
Result: PKR 37,500 (5% of overall)
```

**Step 6: Review Working Papers**

All working papers generated in DOCX format:
- `Overall_Materiality_WP.docx` (PL-03.1)
- `Planning_Materiality_WP.docx` (PL-03.2)
- `Performance_Materiality_WP.docx` (PL-03.3)
- `Triviality_Threshold_WP.docx` (PL-03.4)

## Sample Test Data

Use this data to test all 4 skills:

```
Entity: ABC Manufacturing Ltd
Year End: December 31, 2024
Entity Type: Profit-oriented manufacturing

Financial Data:
  Profit Before Tax: PKR 15,000,000
  Total Revenue: PKR 250,000,000
  Total Assets: PKR 180,000,000
  Gross Profit: PKR 45,000,000
  Total Equity: PKR 75,000,000

Prior Year:
  Prior Year Materiality: PKR 600,000

Risk Assessment:
  Control Environment: Adequate
  Misstatement History: Few minor adjustments
  First-Year Audit: No
```

**Expected Results**:
- Overall Materiality: PKR 750,000 (5% of PBT)
- Planning Materiality: PKR 750,000 (equals overall)
- Performance Materiality: PKR 560,000 (75% - based on adequate controls, not first year)
- Triviality Threshold: PKR 37,500 (5% of overall)

## Deliverables Summary

### Assignment Requirements Met

✅ **4 Working Skills Created**
- overall-materiality
- planning-materiality
- performance-materiality
- triviality-threshold

✅ **Each Skill is 100-900 Lines**
- SKILL.md files: 150-400 lines each
- Python scripts: 200-600 lines each
- Total: Well within requirements

✅ **Clear Outcome for Each Skill**
1. Overall Materiality: PKR amount + working paper
2. Planning Materiality: PKR amount + working paper
3. Performance Materiality: PKR amount + risk assessment + working paper
4. Triviality: PKR threshold + usage guide + working paper

✅ **Measurable Results**
- **Time Saved**: 30-60 min → 5-10 min (83-85% reduction)
- **Quality Improvement**: Consistent ISA 320/450 compliance
- **Error Reduction**: Automated calculations eliminate manual errors
- **Documentation**: Professional working papers every time

✅ **Actually Usable**
- Real audit work application
- ISA 320/450 compliant
- ICAP Practice Manual format
- Ready for supervisor review

### Documentation Provided

1. **README.md** (this file) - Project overview and usage guide
2. **4 × SKILL.md** - Detailed skill instructions for Claude
3. **3 × Reference docs** - ISA 320, ICAP, Benchmark Selection guidance
4. **6 × Python scripts** - Complete calculation and generation logic

### Working Papers Generated

All working papers include:
- ✅ Client name, year-end, WP reference
- ✅ Calculation details with ISA references
- ✅ Professional judgment rationale
- ✅ Preparer and reviewer sign-off sections
- ✅ ICAP Practice Manual compliant format
- ✅ Ready for audit file

## Benefits Achieved

### Time Savings
| Task | Manual Time | Automated Time | Savings |
|------|-------------|----------------|---------|
| Overall Materiality | 15-20 min | 2-3 min | 13-17 min (85%) |
| Planning Materiality | 5-10 min | 1-2 min | 4-8 min (80%) |
| Performance Materiality | 10-15 min | 3-5 min | 7-10 min (70%) |
| Triviality Threshold | 5 min | 1-2 min | 3-4 min (75%) |
| **Total** | **30-60 min** | **5-10 min** | **25-50 min (83%)** |

### Quality Improvements

1. **Consistency**: Same calculation logic every time
2. **Compliance**: ISA 320/450 requirements built-in
3. **Documentation**: Professional working papers automatically
4. **Accuracy**: No manual calculation errors
5. **Completeness**: All required elements included
6. **Reviewability**: Clear rationale for all judgments

### Risk Reduction

- ❌ Eliminates manual calculation errors
- ❌ Prevents missing ISA requirements
- ❌ Avoids inconsistent documentation
- ❌ Reduces need for supervisor corrections
- ✅ Ensures ISA 320/450 compliance
- ✅ Provides audit trail of calculations

## Real-World Application

### When to Use These Skills

**Every Audit Engagement:**
- Planning phase materiality determination
- Documenting materiality in audit file
- Generating working papers for supervisor review

**Specific Scenarios:**
- New client engagements (first-year audit flag)
- Listed company audits (lower PM due to higher risk)
- Financial institution audits (asset-based materiality)
- Not-for-profit audits (revenue/expense based)
- Volatile profit situations (revenue-based materiality)

### Integration with Audit Workflow

1. **Engagement Planning**: Use overall-materiality to set audit scope
2. **Risk Assessment**: Use performance-materiality with assessed risks
3. **Fieldwork**: Use triviality threshold for accumulating differences
4. **File Documentation**: Include all 4 working papers in audit file

## ISA Compliance

### ISA 320 - Materiality in Planning and Performing an Audit

✅ **Para 10**: Overall materiality determination - `overall-materiality` skill
✅ **Para 11**: Performance materiality determination - `performance-materiality` skill
✅ **Para 14**: Documentation requirements - All working papers
✅ **Para A8**: Benchmark selection guidance - Built into calculations
✅ **Para A13**: PM factors - Risk assessment in `performance-materiality`

### ISA 450 - Evaluation of Misstatements

✅ **Para A2**: Clearly trivial definition - `triviality-threshold` skill
✅ **Para A3**: Accumulation guidance - Usage notes in working paper

### ICAP Practice Manual

✅ Working paper format (Revised 2012)
✅ Preparer/reviewer sign-off sections
✅ Proper referencing (PL-03.1 through PL-03.4)
✅ Cross-references to financial statements
✅ Professional documentation standards

## Testing Results

Tested with sample data (ABC Manufacturing Ltd):

| Skill | Expected Result | Actual Result | Status |
|-------|----------------|---------------|---------|
| Overall | PKR 750,000 | ✅ PKR 750,000 | Pass |
| Planning | PKR 750,000 | ✅ PKR 750,000 | Pass |
| Performance | PKR 560,000 (75%) | ✅ PKR 560,000 | Pass |
| Triviality | PKR 37,500 (5%) | ✅ PKR 37,500 | Pass |

All working papers generated successfully in DOCX format.

## Future Enhancements

Potential improvements for v2.0:
1. Support for group audits (component materiality)
2. Class-level materiality wizard
3. Materiality revision tracker during audit
4. Integration with audit management software
5. Multi-currency support
6. Historical trend analysis
7. Benchmark comparison across industry peers

## Troubleshooting

### Common Issues

**Issue**: "python-docx not installed"
**Solution**: `pip install python-docx`

**Issue**: "File not found: financial_data.json"
**Solution**: Run overall-materiality skill first to create the file

**Issue**: "PDF parsing not working"
**Solution**: Use Excel/CSV or manual entry instead (PDF parsing is basic)

**Issue**: "Working paper formatting looks off"
**Solution**: Ensure Microsoft Word or compatible software is installed

## Support

For questions or issues:
1. Check SKILL.md files for detailed instructions
2. Review reference documentation in `/references/`
3. Test with sample data provided above
4. Contact: [Your Email/Contact]

## License and Usage

This project is created for educational purposes (University Assignment A1).
Free to use and modify for audit practice purposes.

**Disclaimer**: These skills assist with audit calculations but do not replace professional judgment. Auditors remain responsible for compliance with ISA and ICAP requirements.

---

## Assignment Deliverables Checklist

✅ **4 Skills Created** (overall, planning, performance, triviality)
✅ **100-900 Lines per Skill** (SKILL.md + Python scripts)
✅ **Clear Outcome** (PKR amounts + working papers)
✅ **Measurable Results** (30-60 min → 5-10 min)
✅ **Actually Usable** (Real audit work)
✅ **README Documentation** (This file)
✅ **Demo-Ready** (Sample data + expected results)
✅ **Replaces Manual Work** (Documented time savings)

**Project Complete**: Ready for demonstration and submission! 🎉

---

**Created by**: Raza
**Date**: January 2026
**Version**: 1.0.0
**For**: University Assignment (A1: Extract Your Human Job Into Skills)
