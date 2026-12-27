"""Model parameters for Indian HT-I(A) industrial utility plant.

Each entry: (central, low, high, status, source).
Monetary values are in 2026 INR excluding GST.
"""

PARAMS = {
    # Finance
    "discount_rate": (0.10, 0.08, 0.12, "assumption", "industrial WACC benchmark"),
    "horizon_yr": (15, 15, 15, "assumption", "evaluation period"),
    "tariff_real_escalation": (0.02, 0.0, 0.04, "assumption", "annual tariff escalation"),

    # Grid & Tariff (TGSPDCL FY26-27 HT-I(A) 11 kV reference)
    "ef_grid_t_per_MWh": (0.716, 0.716, 0.716, "official", "CEA India CO2 baseline"),
    "energy_charge_inr": (7.65, 7.65, 7.65, "official", "TGSPDCL FY26-27 HT-I(A)"),
    "demand_charge_inr": (500, 500, 500, "official", "INR/kVA/month normal"),
    "demand_penal_inr": (1000, 1000, 1000, "official", "2x charge on excess demand"),
    "tod_peak_surcharge": (1.50, 1.50, 1.50, "official", "peak slot INR/kWh"),
    "tod_daytime_rebate": (-0.50, -0.50, -0.50, "official", "10:00-18:00 rebate INR/kWh"),
    "pf_penalty_threshold": (0.90, 0.90, 0.90, "official", "minimum PF to avoid penalty"),

    # E1: Compressed air leak audit & pressure optimization
    "ca_saving_frac": (0.20, 0.10, 0.30, "literature", "BEE India / DOE leak reduction"),
    "ca_capex": (150_000, 100_000, 220_000, "quote", "ultrasonic audit + valve repairs"),
    "ca_om": (25_000, 15_000, 35_000, "assumption", "annual leak check"),
    "ca_life": (10, 10, 10, "assumption", ""),

    # E2: Chiller sequencing & VFD retrofit
    "chiller_saving_frac": (0.15, 0.10, 0.22, "literature", "VFD on secondary pumps/chillers"),
    "chiller_capex": (650_000, 500_000, 850_000, "quote", "VFD + controls retrofit"),
    "chiller_om": (30_000, 20_000, 45_000, "assumption", "annual preventive service"),
    "chiller_life": (12, 12, 12, "assumption", ""),

    # E3: Base-load / idle HVAC control
    "base_saving_frac": (0.10, 0.05, 0.15, "literature", "automated scheduling & timers"),
    "base_capex": (120_000, 80_000, 180_000, "assumption", "timers, contactors, sub-meters"),
    "base_life": (10, 10, 10, "assumption", ""),

    # E4: Automatic Power Factor Correction (APFC) panel
    "pfc_kvar": (200, 200, 200, "design", "sized for 0.82 -> 0.98 PF"),
    "pfc_pf_after": (0.98, 0.96, 0.99, "assumption", "APFC bank target"),
    "pfc_capex": (280_000, 220_000, 350_000, "quote", "200 kVAR detuned APFC panel"),
    "pfc_life": (15, 15, 15, "assumption", ""),
}

GST = 0.18
HOURS_OPERATING_PER_MONTH = 24 * 26  # typical 3-shift pharma utility operation


def central():
    return {k: v[0] for k, v in PARAMS.items()}
