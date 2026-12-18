#!/usr/bin/env python3
"""Python runner and input validator for gro-budget-pacing-scaling-guardrails."""

import argparse
import json
import sys
from pathlib import Path
from typing import Any, Dict, List

SKILL_SPEC: Dict[str, Any] = json.loads(r"""{
  "id": "346",
  "slug": "gro-budget-pacing-scaling-guardrails",
  "title": "Safe Paid Ad Budget Scaling Guardrails Without Resetting Learning",
  "description": "Establishes safe vertical and horizontal paid ad budget scaling guardrails, pacing formulas, and automated kill-switches to grow spend without resetting algorithm learning or crashing ROAS.",
  "category": "Growth, Paid Ads & CRO",
  "language": "en",
  "nd30Compliant": false,
  "inputsRequired": [
    {
      "field": "Current Spend & Blended MER",
      "detail": "Daily spend by channel, platform ROAS, and total Marketing Efficiency Ratio (Total Revenue / Total Ad Spend)."
    },
    {
      "field": "Target Marginal CPA / ROAS",
      "detail": "Break-even and target unit economics for incremental spend."
    },
    {
      "field": "Monthly Budget Cap & Pacing",
      "detail": "Total monthly budget, days elapsed, and remaining spend."
    },
    {
      "field": "Fulfillment & Ops Capacity",
      "detail": "Inventory stock levels, warehouse throughput, or sales-team demo capacity ceiling."
    }
  ],
  "workflowSteps": [
    {
      "stepTitle": "Verify Scaling Readiness",
      "actions": [
        "Confirm the campaign has exited learning and maintained target CPA/ROAS for at least 5-7 consecutive days.",
        "Check inventory, fulfillment, or sales-team capacity so scaled demand does not break operations."
      ]
    },
    {
      "stepTitle": "Apply Controlled Vertical Scaling Rules",
      "actions": [
        "Increase budgets by <= 15-20% once every 48-72 hours on winning CBO/Search/PMax campaigns.",
        "For aggressive jumps (> 2x), duplicate the winner into a new campaign or use automated rules rather than shocking the live ad set."
      ]
    },
    {
      "stepTitle": "Execute Horizontal Scaling Levers",
      "actions": [
        "Feed 3-5 new winning creative variations per week so the algorithm can unlock broader audience pockets.",
        "Expand to adjacent lookalike/broad segments, new placements, or secondary channels once marginal CPA rises on the primary channel."
      ]
    },
    {
      "stepTitle": "Monitor Daily Pacing and Marginal Efficiency",
      "actions": [
        "Track Daily Pacing % = (Actual MTD Spend / Expected MTD Spend) x 100%.",
        "Compute Marginal ROAS = (Incremental Revenue / Incremental Spend) week-over-week to catch diminishing returns early."
      ]
    },
    {
      "stepTitle": "Enforce Automated Downscale / Kill Guardrails",
      "actions": [
        "If CPA exceeds Target CPA by > 25% for 3 consecutive days post-scale, step budget back down by 15-20%.",
        "Never make multiple major edits (budget + bid + creative) in the same 48-hour window."
      ]
    }
  ],
  "rules": [
    "Safe Vertical Step Size: +15% to +20% max per 48-72 hours.",
    "MER (Marketing Efficiency Ratio) = Total Store/Company Revenue / Total Paid Ad Spend.",
    "Pacing Formula: Daily Target Remaining = (Monthly Budget - Spend to Date) / Days Remaining."
  ],
  "pitfalls": [
    "Panicking over 24-hour attribution lag and cutting budgets before delayed conversions report.",
    "Increasing budget by 100% in one click, forcing the ad platform to buy low-quality inventory immediately.",
    "Scaling spend without scaling creative production, causing rapid fatigue."
  ],
  "checklist": [
    "Scale / Hold / Cut decision matrix with exact CPA and ROAS thresholds.",
    "Daily budget pacing and Marginal ROAS tracking sheet.",
    "Automated ad-platform guardrail ruleset (alerts and spend caps).",
    "Horizontal expansion checklist (creative velocity, geos, channels)."
  ]
}""")


def build_template() -> Dict[str, str]:
    """Create starter JSON keyed by every required field."""
    return {item["field"]: "" for item in SKILL_SPEC["inputsRequired"]}


def validate_payload(payload: Dict[str, Any]) -> Dict[str, Any]:
    """Validate input JSON against required fields."""
    missing: List[str] = []
    present: List[str] = []
    for item in SKILL_SPEC["inputsRequired"]:
        field = item["field"]
        val = payload.get(field)
        if val is None or (isinstance(val, str) and not val.strip()):
            missing.append(field)
        else:
            present.append(field)
    total = len(SKILL_SPEC["inputsRequired"])
    score = round((len(present) / total) * 100, 1) if total else 100.0
    return {
        "skill": SKILL_SPEC["slug"],
        "ready": len(missing) == 0,
        "readinessPercent": score,
        "presentFields": present,
        "missingFields": missing,
    }


def render_runbook(payload: Dict[str, Any]) -> str:
    """Render structured Markdown runbook from supplied inputs."""
    lines = [
        f"# Runbook: [{SKILL_SPEC['id']}] {SKILL_SPEC['title']}",
        f"- Category: {SKILL_SPEC['category']}",
        "",
        "## Provided Inputs",
    ]
    for item in SKILL_SPEC["inputsRequired"]:
        field = item["field"]
        lines.append(f"- **{field}**: {payload.get(field, '<missing>')}")
    lines.append("")
    lines.append("## Workflow Steps")
    for idx, step in enumerate(SKILL_SPEC["workflowSteps"], start=1):
        lines.append(f"{idx}. **{step['stepTitle']}**")
        for act in step["actions"]:
            lines.append(f"   - {act}")
    lines.append("")
    lines.append("## Checklist")
    for chk in SKILL_SPEC["checklist"]:
        lines.append(f"- [ ] {chk}")
    return "\n".join(lines)


def export_markdown_report(payload: Dict[str, Any], out_path: Path) -> None:
    """Write a complete Markdown audit and checklist report to disk."""
    validation = validate_payload(payload)
    sections = [
        render_runbook(payload),
        "",
        "## Readiness Assessment",
        f"- Ready: {validation['ready']}",
        f"- Readiness Score: {validation['readinessPercent']}%",
        f"- Missing Fields: {', '.join(validation['missingFields']) or 'None'}",
        "",
        "## Key Rules & Guardrails",
    ]
    for rule in SKILL_SPEC["rules"]:
        sections.append(f"- {rule}")
    sections.append("")
    sections.append("## Common Pitfalls")
    for pitfall in SKILL_SPEC["pitfalls"]:
        sections.append(f"- {pitfall}")
    out_path.write_text("\n".join(sections) + "\n", encoding="utf-8")


def main() -> int:
    parser = argparse.ArgumentParser(description=f"Runner for {SKILL_SPEC['slug']}")
    parser.add_argument("--info", action="store_true")
    parser.add_argument("--checklist", action="store_true")
    parser.add_argument("--template", metavar="FILE")
    parser.add_argument("--validate", metavar="FILE")
    parser.add_argument("--runbook", metavar="FILE")
    args = parser.parse_args()

    if args.template:
        out_path = Path(args.template)
        out_path.write_text(json.dumps(build_template(), indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
        print(f"Wrote starter input template to {out_path}")
        return 0
    if args.validate:
        data = json.loads(Path(args.validate).read_text(encoding="utf-8"))
        report = validate_payload(data)
        print(json.dumps(report, indent=2, ensure_ascii=False))
        return 0 if report["ready"] else 2
    if args.runbook:
        data = json.loads(Path(args.runbook).read_text(encoding="utf-8"))
        print(render_runbook(data))
        return 0
    if args.checklist:
        for idx, chk in enumerate(SKILL_SPEC["checklist"], start=1):
            print(f"{idx}. [ ] {chk}")
        return 0

    print(json.dumps({
        "id": SKILL_SPEC["id"],
        "slug": SKILL_SPEC["slug"],
        "title": SKILL_SPEC["title"],
        "category": SKILL_SPEC["category"],
        "requiredInputCount": len(SKILL_SPEC["inputsRequired"]),
        "workflowStepCount": len(SKILL_SPEC["workflowSteps"]),
    }, indent=2, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    sys.exit(main())
