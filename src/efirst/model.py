from pathlib import Path
import numpy as np
import pandas as pd

from .params import central

ROOT = Path(__file__).resolve().parents[2]
RAW = ROOT / "data" / "raw"


def load_billing():
    return pd.read_csv(RAW / "plant_billing_monthly.csv")


def load_tariff():
    df = pd.read_csv(RAW / "indian_ht_tariff.csv")
    return dict(zip(df["parameter"], df["value"].astype(float)))


def pf_penalty_inr(kwh, pf, threshold=0.90, rate=7.65):
    # Simplified HT penalty estimate when PF drops below 0.90
    if pf >= threshold:
        return 0.0
    gap = (threshold - pf) / 0.01
    return kwh * rate * (0.01 * gap)


def monthly_bill(kwh, max_kva, pf, tariff):
    energy = kwh * tariff["energy_charge_base"]
    demand = max_kva * tariff["demand_charge_normal"]
    penalty = pf_penalty_inr(
        kwh, pf, tariff["pf_penalty_threshold"], tariff["energy_charge_base"]
    )
    return energy + demand + penalty


def annual_bill(df, tariff, pf_override=None):
    total = 0.0
    for _, r in df.iterrows():
        pf = r["Avg_Power_Factor"] if pf_override is None else pf_override
        total += monthly_bill(r["kWh_Consumed"], r["Max_Demand_kVA"], pf, tariff)
    return total


def annuity(rate, n):
    return rate / (1 - (1 + rate) ** -n) if rate > 0 else 1 / n


def evaluate(measures=None, pfc=False, P=None):
    P = P or central()
    measures = measures or []
    df = load_billing().copy()
    tariff = load_tariff()

    bill0 = annual_bill(df, tariff)

    # Apply energy-saving measures to specific utility loads
    ca_save = df["Compressor_Load_kWh"].copy() * P["ca_saving_frac"] if "E1" in measures else 0.0
    ch_save = df["Chiller_Load_kWh"].copy() * P["chiller_saving_frac"] if "E2" in measures else 0.0
    hv_save = df["HVAC_Load_kWh"].copy() * P["base_saving_frac"] if "E3" in measures else 0.0

    saved_kwh = ca_save + ch_save + hv_save
    df_after = df.copy()
    df_after["kWh_Consumed"] = df["kWh_Consumed"] - saved_kwh

    pf_after = P["pfc_pf_after"] if (pfc or "E4" in measures) else None
    if pf_after is not None:
        # Improving PF directly lowers billed kVA for the same kW load
        df_after["Max_Demand_kVA"] = (
            df["Max_Demand_kVA"] * (df["Avg_Power_Factor"] / pf_after)
        )

    bill1 = annual_bill(df_after, tariff, pf_override=pf_after)

    capex = 0.0
    om = 0.0
    items = []
    if "E1" in measures:
        items.append(("E1_CompressedAir", P["ca_capex"], P["ca_om"], P["ca_life"]))
    if "E2" in measures:
        items.append(("E2_ChillerVFD", P["chiller_capex"], P["chiller_om"], P["chiller_life"]))
    if "E3" in measures:
        items.append(("E3_HVACControl", P["base_capex"], 0.0, P["base_life"]))
    if pfc or "E4" in measures:
        items.append(("E4_APFC", P["pfc_capex"], 0.0, P["pfc_life"]))

    for _, c, o, _ in items:
        capex += c
        om += o

    H = int(P["horizon_yr"])
    r = P["discount_rate"]
    savings_y1 = bill0 - bill1
    net_y1 = savings_y1 - om

    cf = np.zeros(H + 1)
    cf[0] = -capex
    for y in range(1, H + 1):
        esc = (1 + P["tariff_real_escalation"]) ** (y - 1)
        cf[y] = esc * savings_y1 - om
        for _, c, _, life in items:
            if life < H and y % int(life) == 0 and y < H:
                cf[y] -= c

    disc = (1 + r) ** -np.arange(H + 1)
    npv = float(np.sum(cf * disc))
    payback_yr = capex / net_y1 if net_y1 > 0 else float("nan")

    total_kwh0 = df["kWh_Consumed"].sum()
    total_kwh1 = df_after["kWh_Consumed"].sum()
    kwh_saved = total_kwh0 - total_kwh1
    co2_saved_t = (kwh_saved / 1000.0) * P["ef_grid_t_per_MWh"]

    return {
        "bill0_inr": round(bill0, 0),
        "bill1_inr": round(bill1, 0),
        "savings_y1_inr": round(savings_y1, 0),
        "om_inr": round(om, 0),
        "capex_inr": round(capex, 0),
        "payback_yr": round(payback_yr, 2),
        "payback_months": round(payback_yr * 12, 1),
        "npv_inr": round(npv, 0),
        "kwh_saved": round(kwh_saved, 0),
        "co2_saved_t": round(co2_saved_t, 2),
        "pf_after": pf_after if pf_after is not None else round(df["Avg_Power_Factor"].mean(), 3),
    }


if __name__ == "__main__":
    print("APFC only (E4):", evaluate(measures=["E4"]))
    print("Full package (E1-E4):", evaluate(measures=["E1", "E2", "E3", "E4"]))