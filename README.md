# Safe Paid Ad Budget Scaling Guardrails Without Resetting Learning (Rào chắn an toàn khi tăng ngân sách quảng cáo không làm hỏng máy học)

> **Category / Danh mục:** Growth, Paid Ads & CRO | **Repository:** `vbc-official/gro-budget-pacing-scaling-guardrails` | **License:** MIT

- **EN:** Establishes safe vertical and horizontal paid ad budget scaling guardrails, pacing formulas, and automated kill-switches to grow spend without resetting algorithm learning or crashing ROAS.
- **VI:** **Rào chắn an toàn khi tăng ngân sách quảng cáo không làm hỏng máy học** - Thiết lập ngưỡng tăng ngân sách theo chiều dọc và chiều ngang, công thức điều tiết chi tiêu và cơ chế tự ngắt an toàn để mở rộng quy mô mà không làm sập ROAS hay reset thuật toán.

---

## 1. Overview & Core Capabilities / Tổng quan & Chức năng

This bilingual SEO skill equips AI agents and practitioners with a complete, repeatable execution workflow for **Safe Paid Ad Budget Scaling Guardrails Without Resetting Learning** (**Rào chắn an toàn khi tăng ngân sách quảng cáo không làm hỏng máy học**):
1. **Input Schema Enforcement / Kiểm tra đầu vào:** Validates 4 required input fields before execution begins.
2. **Structured 5-Step Workflow / Quy trình 5 bước chuẩn:** Guides execution from discovery and standards checks through final deliverable generation.
3. **Guardrails & Quality Gate / Kiểm soát chất lượng:** Enforces domain rules, highlights common failure modes, and provides a 4-item verification checklist.

## 2. When to Use & Sample Prompts / Khi nào sử dụng & Câu lệnh mẫu

- Doubling or tripling daily ad budgets on winning campaigns causes CPA to spike 40%+ overnight.
- Finance/marketing teams need a disciplined monthly budget pacing tracker with clear scale/hold/cut rules.
- Scaling into peak seasons or post-funding growth targets.

**Sample Prompts (EN / VI):**
- *"Use `gro-budget-pacing-scaling-guardrails` to execute Safe Paid Ad Budget Scaling Guardrails Without Resetting Learning for my current project."*
- *"Áp dụng skill `gro-budget-pacing-scaling-guardrails` (Rào chắn an toàn khi tăng ngân sách quảng cáo không làm hỏng máy học) cho dự án hiện tại và xuất checklist nghiệm thu."*
- *"Generate the required input template and verification checklist for Safe Paid Ad Budget Scaling Guardrails Without Resetting Learning."*

## 3. Core Principles & Standards / Nguyên tắc & Tiêu chuẩn

- Scale budgets gradually (15-20% every 48-72 hours) so ad platforms do not reset the learning phase.
- Pair vertical scaling (more budget on winners) with horizontal scaling (new creatives, geos, channels).
- Always evaluate scaling decisions on marginal CPA/ROAS (MER), not blended historical averages.

## 4. Required Inputs / Dữ liệu đầu vào

| Input Field | Requirement & Format |
| :--- | :--- |
| **Current Spend & Blended MER** | Daily spend by channel, platform ROAS, and total Marketing Efficiency Ratio (Total Revenue / Total Ad Spend). |
| **Target Marginal CPA / ROAS** | Break-even and target unit economics for incremental spend. |
| **Monthly Budget Cap & Pacing** | Total monthly budget, days elapsed, and remaining spend. |
| **Fulfillment & Ops Capacity** | Inventory stock levels, warehouse throughput, or sales-team demo capacity ceiling. |

**Sample JSON Payload (`input.json`):**
```json
{
  "Current Spend & Blended MER": "<Daily spend by channel, platform ROAS, and total>",
  "Target Marginal CPA / ROAS": "<Break-even and target unit economics for increme>",
  "Monthly Budget Cap & Pacing": "<Total monthly budget, days elapsed, and remainin>",
  "Fulfillment & Ops Capacity": "<Inventory stock levels, warehouse throughput, or>"
}
```

## 5. Step-by-Step Workflow / Quy trình thực hiện từng bước

### Step 1: Verify Scaling Readiness
  - Confirm the campaign has exited learning and maintained target CPA/ROAS for at least 5-7 consecutive days.
  - Check inventory, fulfillment, or sales-team capacity so scaled demand does not break operations.

### Step 2: Apply Controlled Vertical Scaling Rules
  - Increase budgets by <= 15-20% once every 48-72 hours on winning CBO/Search/PMax campaigns.
  - For aggressive jumps (> 2x), duplicate the winner into a new campaign or use automated rules rather than shocking the live ad set.

### Step 3: Execute Horizontal Scaling Levers
  - Feed 3-5 new winning creative variations per week so the algorithm can unlock broader audience pockets.
  - Expand to adjacent lookalike/broad segments, new placements, or secondary channels once marginal CPA rises on the primary channel.

### Step 4: Monitor Daily Pacing and Marginal Efficiency
  - Track Daily Pacing % = (Actual MTD Spend / Expected MTD Spend) x 100%.
  - Compute Marginal ROAS = (Incremental Revenue / Incremental Spend) week-over-week to catch diminishing returns early.

### Step 5: Enforce Automated Downscale / Kill Guardrails
  - If CPA exceeds Target CPA by > 25% for 3 consecutive days post-scale, step budget back down by 15-20%.
  - Never make multiple major edits (budget + bid + creative) in the same 48-hour window.

## 6. Rules, Formulas & Guardrails / Quy tắc & Định mức kiểm soát

- Safe Vertical Step Size: +15% to +20% max per 48-72 hours.
- MER (Marketing Efficiency Ratio) = Total Store/Company Revenue / Total Paid Ad Spend.
- Pacing Formula: Daily Target Remaining = (Monthly Budget - Spend to Date) / Days Remaining.

## 7. Common Pitfalls & Verification Checklist / Lỗi thường gặp & Checklist nghiệm thu

### Common Pitfalls to Avoid
- [!] Panicking over 24-hour attribution lag and cutting budgets before delayed conversions report.
- [!] Increasing budget by 100% in one click, forcing the ad platform to buy low-quality inventory immediately.
- [!] Scaling spend without scaling creative production, causing rapid fatigue.

### Verification Checklist
- [ ] Scale / Hold / Cut decision matrix with exact CPA and ROAS thresholds.
- [ ] Daily budget pacing and Marginal ROAS tracking sheet.
- [ ] Automated ad-platform guardrail ruleset (alerts and spend caps).
- [ ] Horizontal expansion checklist (creative velocity, geos, channels).

## 8. Installation & Repository Layout / Hướng dẫn Cài đặt & Cấu trúc Kho

### Quick Install / Cài đặt nhanh
```bash
git clone https://github.com/vbc-official/gro-budget-pacing-scaling-guardrails.git
```

- **Antigravity Plugin:** Copy this repository into `%USERPROFILE%\.gemini\config\plugins\gro-budget-pacing-scaling-guardrails` (Windows) or `~/.gemini/config/plugins/gro-budget-pacing-scaling-guardrails` (macOS/Linux).
- **Standalone Skill (Antigravity / Claude Code / Codex / Cursor / Gemini CLI):** Copy `skills/gro-budget-pacing-scaling-guardrails/` into `.agents/skills/gro-budget-pacing-scaling-guardrails` or `.claude/skills/gro-budget-pacing-scaling-guardrails`.

### Repository Layout / Cấu trúc tệp
```text
gro-budget-pacing-scaling-guardrails/
├── SKILL.md                              # Bilingual EN/VI agent instruction specification
├── skills/gro-budget-pacing-scaling-guardrails/SKILL.md         # Plugin-compatible skill path
├── plugin.json                           # Antigravity plugin manifest
├── README.md                             # Bilingual EN/VI user & SEO guide
└── assets/icon.svg
```

## License / Giấy phép

MIT License - Copyright (c) 2026 Vietnam Enterprise Community Development Co., Ltd. (VBC).
