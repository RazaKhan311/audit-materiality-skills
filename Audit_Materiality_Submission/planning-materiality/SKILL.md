---
name: planning-materiality
description: Calculate Planning Materiality per ISA 320.10. Typically equals Overall Materiality but may be adjusted for specific risks. Generates ISA 320 compliant working papers. Replaces manual 5-10 min calculation and documentation.
tags:
  - audit
  - materiality
  - ISA-320
  - planning
  - ICAP
version: 1.0.0
author: Raza (Audit Materiality Skills)
---

# Planning Materiality Calculation Skill

## Purpose

This skill calculates **Planning Materiality** per ISA 320.10. In most cases, planning materiality equals overall materiality for the financial statements as a whole. Adjustments may be made for known specific risks or circumstances.

**Time Saved**: From 5-10 minutes to 1-2 minutes.

## When to Use This Skill

Use after calculating overall materiality when you need to:
- Determine planning materiality for audit planning phase
- Document whether planning materiality equals overall materiality
- Consider adjustments for specific risks or entity circumstances
- Generate ICAP-compliant working paper (WP Ref: PL-03.2)

## Prerequisites

- Overall materiality must be calculated first (use `overall-materiality` skill)
- Have `overall_materiality.json` and `financial_data.json` files

## Usage Instructions for Claude

### 1. Verify Prerequisites

Check that these files exist:
- `overall_materiality.json`
- `financial_data.json`

If missing, prompt user to run overall-materiality skill first.

### 2. Calculate Planning Materiality

```bash
python3 ~/.claude/skills/audit-materiality/scripts/calculate_planning.py \
  --overall-materiality overall_materiality.json \
  --data financial_data.json \
  --output planning_materiality.json
```

### 3. Display Results

Show the user:
- Overall materiality amount
- Planning materiality amount
- Whether they are equal or if adjustments were made
- Rationale for the determination

### 4. Generate Working Paper (Optional)

Ask if user wants working paper:

```bash
python3 ~/.claude/skills/audit-materiality/scripts/generate_workpaper.py \
  --type planning \
  --data financial_data.json \
  --result planning_materiality.json \
  --output "Planning_Materiality_WP.docx" \
  --preparer "<preparer_name>" \
  --reviewer "<reviewer_name>"
```

### 5. Provide Summary

```
PLANNING MATERIALITY: PKR X,XXX,XXX

Note: Planning materiality [equals/differs from] overall materiality.
      Performance materiality (ISA 320.11) will be used to address
      specific risk factors and aggregation risk.

Files created:
  • planning_materiality.json
  • Planning_Materiality_WP.docx (if generated)

Next step: Calculate Performance Materiality (50-85% of overall)
```

## ISA 320 Guidance

Per ISA 320.10:
- Planning materiality is typically the same as overall materiality
- Performance materiality (ISA 320.11) is used to address risks
- Class-level materiality may be needed for specific transactions/balances

## Example Output

```
PLANNING MATERIALITY CALCULATION
=================================

Overall Materiality: PKR 750,000
Planning Materiality: PKR 750,000

Relationship: Planning materiality EQUALS overall materiality

Rationale:
  • Per ISA 320, planning materiality typically equals overall materiality
    for financial statements as a whole
  • Performance materiality will be calculated separately to address
    aggregation risk and specific risk factors per ISA 320.11
  • No specific circumstances identified that would warrant adjustment
    to planning materiality
```

---

**End of Skill Definition**
