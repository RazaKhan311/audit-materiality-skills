---
name: performance-materiality
description: Calculate Performance Materiality per ISA 320.11. Determines PM as 50-85% of Overall Materiality based on comprehensive risk factor assessment (control environment, prior misstatements, first-year audit, entity complexity). Generates ISA 320 compliant working papers. Replaces manual 10-15 min risk assessment and calculation.
tags:
  - audit
  - materiality
  - ISA-320
  - performance
  - risk-assessment
  - ICAP
version: 1.0.0
author: Raza (Audit Materiality Skills)
---

# Performance Materiality Calculation Skill

## Purpose

This skill calculates **Performance Materiality** per ISA 320.11 by:
- Assessing risk factors per ISA 320.A13
- Determining appropriate percentage (50-85% of overall materiality)
- Calculating PM amount
- Documenting professional judgment
- Generating ICAP-compliant working paper

**Time Saved**: From 10-15 minutes manual risk assessment to 3-5 minutes automated.

## When to Use This Skill

Use after calculating overall materiality when you need to:
- Determine performance materiality for assessing risks (ISA 320.11)
- Set materiality levels for nature, timing, extent of audit procedures
- Reduce aggregation risk to appropriately low level
- Document risk factor considerations
- Generate working paper (WP Ref: PL-03.3)

## Prerequisites

- Overall materiality calculated (use `overall-materiality` skill)
- Financial data with risk factor information

Required files:
- `overall_materiality.json`
- `financial_data.json` (should include control_environment, misstatement_history, first_year_audit)

## How It Works

### Risk Factor Assessment (ISA 320.A13)

The skill automatically assesses these factors:

1. **Control Environment** (Strong/Adequate/Weak)
   - Strong → +5% (can use higher PM)
   - Adequate → No adjustment (75% typical)
   - Weak → -10% (must use lower PM)

2. **Prior Period Misstatements**
   - None or minimal → +5%
   - Few minor adjustments → No adjustment
   - Multiple or material → -10%

3. **First-Year Audit**
   - Yes → -10% (limited entity knowledge)
   - No → No adjustment

4. **Entity Type/Complexity**
   - Listed company → -5% (higher expectations)
   - Financial institution → -5% (regulatory risk)
   - Other → No adjustment

5. **Number of Significant Areas**
   - Many (>8) → -5% (higher aggregation risk)
   - Few (<4) → +5% (lower aggregation risk)
   - Moderate → No adjustment

**Result**: PM percentage between 50% (high risk) and 85% (low risk)

## Usage Instructions for Claude

### 1. Verify Prerequisites

Check for required files:
```
overall_materiality.json
financial_data.json
```

### 2. Calculate Performance Materiality

**Auto-assess risks (recommended):**
```bash
python3 ~/.claude/skills/audit-materiality/scripts/calculate_performance.py \
  --overall-materiality overall_materiality.json \
  --data financial_data.json \
  --output performance_materiality.json
```

**Override percentage (if needed):**
```bash
python3 ~/.claude/skills/audit-materiality/scripts/calculate_performance.py \
  --overall-materiality overall_materiality.json \
  --data financial_data.json \
  --percentage 75 \
  --output performance_materiality.json
```

### 3. Display Results

Show the user:
```
PERFORMANCE MATERIALITY CALCULATION
====================================

Overall Materiality: PKR X,XXX,XXX

Risk Factor Assessment:
  • [Factor 1]: [Adjustment] - [Reasoning]
  • [Factor 2]: [Adjustment] - [Reasoning]
  ...

Performance Materiality: [XX]% of Overall = PKR XXX,XXX

Purpose:
  • Assess risks of material misstatement
  • Determine nature, timing, extent of procedures
  • Reduce aggregation risk per ISA 320.A12
```

### 4. Generate Working Paper

```bash
python3 ~/.claude/skills/audit-materiality/scripts/generate_workpaper.py \
  --type performance \
  --data financial_data.json \
  --result performance_materiality.json \
  --output "Performance_Materiality_WP.docx" \
  --preparer "<preparer_name>" \
  --reviewer "<reviewer_name>"
```

### 5. Final Summary

```
PERFORMANCE MATERIALITY: PKR XXX,XXX ([XX]% of Overall Materiality)

This amount will be used to:
  ✓ Assess risks of material misstatement (ISA 320.11)
  ✓ Design audit procedures
  ✓ Determine sample sizes for testing
  ✓ Evaluate individual misstatements

Files created:
  • performance_materiality.json
  • Performance_Materiality_WP.docx

Next step: Calculate Clearly Trivial Threshold (3-5% of overall)
```

## Example: Risk Assessment

```
Entity: ABC Manufacturing Ltd
Overall Materiality: PKR 750,000

RISK FACTOR ASSESSMENT:
======================

Factor: Adequate control environment
  Adjustment: 0%
  Reasoning: Controls operating but not exceptional

Factor: Few minor prior period adjustments
  Adjustment: 0%
  Reasoning: Normal level of adjustments expected

Factor: Third year of engagement (not first-year)
  Adjustment: 0%
  Reasoning: Established relationship with entity

Total Adjustments: 0%
Percentage: 75% (default for moderate risk)

PERFORMANCE MATERIALITY: PKR 560,000
  (75% of PKR 750,000 Overall Materiality)
```

## ISA 320 Compliance

This skill ensures compliance with:
- **ISA 320.11**: PM determination for assessing risks and designing procedures
- **ISA 320.A12**: PM reduces aggregation risk to appropriately low level
- **ISA 320.A13**: Factors affecting PM (controls, prior misstatements, entity knowledge)
- **ISA 320.14(c)**: Documentation of PM and factors considered

## Quality Control

The skill ensures:
- ✅ PM percentage within 50-85% range per ISA 320.A13
- ✅ Risk factors systematically assessed
- ✅ Professional judgment documented
- ✅ Rationale for percentage selection clear
- ✅ Compliance with ISA 320 demonstrated

---

**End of Skill Definition**
