#!/usr/bin/env node
"use strict";

const fs = require("fs");
const path = require("path");

const SKILL_SPEC = {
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
};

function buildTemplate() {
  const tpl = {};
  for (const item of SKILL_SPEC.inputsRequired) {
    tpl[item.field] = "";
  }
  return tpl;
}

function validateInput(payload) {
  const present = [];
  const missing = [];
  for (const item of SKILL_SPEC.inputsRequired) {
    const val = payload[item.field];
    if (val === undefined || val === null || String(val).trim() === "") missing.push(item.field);
    else present.push(item.field);
  }
  const total = SKILL_SPEC.inputsRequired.length;
  const score = total > 0 ? Math.round((present.length / total) * 1000) / 10 : 100;
  return { slug: SKILL_SPEC.slug, ready: missing.length === 0, readinessPercent: score, presentFields: present, missingFields: missing };
}

function main() {
  const args = process.argv.slice(2);
  const tplIdx = args.indexOf("--template");
  if (tplIdx !== -1 && args[tplIdx + 1]) {
    const target = path.resolve(args[tplIdx + 1]);
    fs.writeFileSync(target, JSON.stringify(buildTemplate(), null, 2) + "\n", "utf8");
    console.log("Created template:", target);
    return;
  }
  const valIdx = args.indexOf("--validate");
  if (valIdx !== -1 && args[valIdx + 1]) {
    const result = validateInput(JSON.parse(fs.readFileSync(path.resolve(args[valIdx + 1]), "utf8")));
    console.log(JSON.stringify(result, null, 2));
    if (!result.ready) process.exitCode = 2;
    return;
  }
  if (args.includes("--checklist")) {
    SKILL_SPEC.checklist.forEach((item, i) => console.log(`${i + 1}. [ ] ${item}`));
    return;
  }
  console.log(JSON.stringify({
    id: SKILL_SPEC.id,
    slug: SKILL_SPEC.slug,
    title: SKILL_SPEC.title,
    category: SKILL_SPEC.category,
    requiredFields: SKILL_SPEC.inputsRequired.map((x) => x.field),
  }, null, 2));
}

if (require.main === module) {
  main();
}

module.exports = { SKILL_SPEC, buildTemplate, validateInput };
