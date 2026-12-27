# Industrial Utility Cost Optimizer (HT-I Industrial Tariff)

A Python-based techno-economic model for evaluating electricity cost-optimization measures in a continuous-operation industrial/biopharma utility plant under Indian HT industrial tariff structures (benchmarked to TGSPDCL FY 2026–27 HT-I(A) 11 kV rates).

## Objective
Quantify the annual bill savings, Capex, simple payback period, 15-year NPV, and CO₂ reduction from four practical utility interventions:
- **E1 — Compressed Air Package:** Ultrasonic leak audit and pressure optimization (20% load reduction assumption)
- **E2 — Chiller VFD Retrofit:** Variable frequency drives & sequencing on secondary pumps/chillers (15% reduction)
- **E3 — HVAC Idle/Base-Load Control:** Scheduling, timers, and sub-metering (10% reduction)
- **E4 — APFC Panel (200 kVAR):** Automatic Power Factor Correction lifting plant PF from 0.81–0.85 to 0.98

## Key Assumptions (`data/raw/`)
- **Tariff (`indian_ht_tariff.csv`):** ₹7.65/kWh base energy charge, ₹500/kVA/month normal demand charge, 0.90 PF penalty threshold.
- **Plant Profile (`plant_billing_monthly.csv`):** 12-month synthetic utility load profile (180–228 MWh/month, 402–505 kVA peak demand, 0.81–0.85 baseline PF) with summer chiller load spikes.
- **Financials:** 10% discount rate, 15-year evaluation horizon, 2% annual tariff escalation.

## Results Summary

| Scenario | Annual Bill (₹) | Year 1 Savings (₹) | Capex (₹) | Simple Payback | 15-Yr NPV (₹) | kWh Saved | CO₂ Saved (t/yr) |
|---|---|---|---|---|---|---|---|
| **Baseline** | 2,20,38,318 | — | — | — | — | — | — |
| **APFC Only (E4)** | 2,03,63,714 | 16,74,604 | 2,80,000 | **2.0 months** | 1,39,08,286 | 0 | 0 |
| **Full Package (E1–E4)** | 1,80,75,599 | 39,62,719 | 12,00,000 | **3.7 months** | 3,16,45,080 | 299,100 | 214.16 |

## Project Structure
