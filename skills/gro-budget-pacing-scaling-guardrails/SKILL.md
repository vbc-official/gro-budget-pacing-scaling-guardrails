---
name: gro-budget-pacing-scaling-guardrails
description: >-
  Use when: Doubling or tripling daily ad budgets on winning campaigns causes CPA to spike 40%+ overnight. Establishes safe vertical and horizontal paid ad budget scaling guardrails, pacing formulas, and automated kill-switches to grow spend without resetting algorithm learning or crashing ROAS. Produces: Scale / Hold / Cut decision matrix with exact CPA and ROAS thresholds. | Kích hoạt khi cần: Rào chắn an toàn khi tăng ngân sách quảng cáo không làm hỏng máy học - Thiết lập ngưỡng tăng ngân sách theo chiều dọc và chiều ngang, công thức điều tiết chi tiêu và cơ chế tự ngắt an toàn để mở rộng quy mô mà không làm sập ROAS hay reset thuật toán..
---

# Safe Paid Ad Budget Scaling Guardrails Without Resetting Learning (Rào chắn an toàn khi tăng ngân sách quảng cáo không làm hỏng máy học)

> **Language Rule / Quy tắc ngôn ngữ:** Respond in the user's language (English or Vietnamese) or bilingually when requested.
> **Category / Danh mục:** Growth, Paid Ads & CRO | **Repository:** `vbc-official/gro-budget-pacing-scaling-guardrails`
> **VI Summary:** Thiết lập ngưỡng tăng ngân sách theo chiều dọc và chiều ngang, công thức điều tiết chi tiêu và cơ chế tự ngắt an toàn để mở rộng quy mô mà không làm sập ROAS hay reset thuật toán.

## 1. When to Use / Khi nào kích hoạt
- Doubling or tripling daily ad budgets on winning campaigns causes CPA to spike 40%+ overnight.
- Finance/marketing teams need a disciplined monthly budget pacing tracker with clear scale/hold/cut rules.
- Scaling into peak seasons or post-funding growth targets.

## 2. Core Principles & Standards / Nguyên tắc & Tiêu chuẩn
- Scale budgets gradually (15-20% every 48-72 hours) so ad platforms do not reset the learning phase.
- Pair vertical scaling (more budget on winners) with horizontal scaling (new creatives, geos, channels).
- Always evaluate scaling decisions on marginal CPA/ROAS (MER), not blended historical averages.

## 3. Required Inputs / Dữ liệu đầu vào
| Input Field | Requirement & Format |
| :--- | :--- |
| **Current Spend & Blended MER** | Daily spend by channel, platform ROAS, and total Marketing Efficiency Ratio (Total Revenue / Total Ad Spend). |
| **Target Marginal CPA / ROAS** | Break-even and target unit economics for incremental spend. |
| **Monthly Budget Cap & Pacing** | Total monthly budget, days elapsed, and remaining spend. |
| **Fulfillment & Ops Capacity** | Inventory stock levels, warehouse throughput, or sales-team demo capacity ceiling. |

## 4. Step-by-Step Workflow / Quy trình thực hiện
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

## 5. Rules, Formulas & Guardrails / Quy tắc kiểm soát
- Safe Vertical Step Size: +15% to +20% max per 48-72 hours.
- MER (Marketing Efficiency Ratio) = Total Store/Company Revenue / Total Paid Ad Spend.
- Pacing Formula: Daily Target Remaining = (Monthly Budget - Spend to Date) / Days Remaining.

## 6. Common Pitfalls & Verification Checklist / Lỗi thường gặp & Checklist nghiệm thu
### Common Pitfalls to Avoid
- [!] Panicking over 24-hour attribution lag and cutting budgets before delayed conversions report.
- [!] Increasing budget by 100% in one click, forcing the ad platform to buy low-quality inventory immediately.
- [!] Scaling spend without scaling creative production, causing rapid fatigue.

### Verification Checklist
- [ ] Scale / Hold / Cut decision matrix with exact CPA and ROAS thresholds.
- [ ] Daily budget pacing and Marginal ROAS tracking sheet.
- [ ] Automated ad-platform guardrail ruleset (alerts and spend caps).
- [ ] Horizontal expansion checklist (creative velocity, geos, channels).
