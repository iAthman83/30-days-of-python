"""Generate the synthetic course datasets in data/ with fixed seeds.

All files written here are synthetic and released as CC0. Run from the repo root:
    uv run python tools/make_data.py
The generated CSV files are committed, so learners never need to run this.
"""
from pathlib import Path

import numpy as np
import pandas as pd

DATA = Path(__file__).resolve().parent.parent / "data"


def survey_messy():
    rng = np.random.default_rng(2026)
    df = pd.read_csv(DATA / "household-survey.csv")
    n = len(df)
    out = df.copy().astype(object)

    # district: spelling and spacing variants
    variants = {"Gulu": ["Gulu", "gulu", "GULU", " Gulu "], "Arua": ["Arua", "arua ", "ARUA"],
                "Mbale": ["Mbale", "mbale", " Mbale"], "Hoima": ["Hoima", "hoima", "HOIMA "]}
    out["district"] = [rng.choice(variants.get(d, [d])) if rng.random() < 0.6 else d for d in df["district"]]

    # dates in three formats
    dates = pd.to_datetime(df["interview_date"])
    fmts = ["%Y-%m-%d", "%d/%m/%Y", "%d %b %Y"]
    out["interview_date"] = [d.strftime(fmts[rng.integers(0, 3)]) for d in dates]

    # income as text with separators, a currency tag, and different missing markers
    inc = []
    for v in df["monthly_income_ugx"]:
        if pd.isna(v):
            inc.append(rng.choice(["", "N/A", "-"]))
        else:
            r = rng.random()
            inc.append(f"{int(v):,}" if r < 0.3 else (f"UGX {int(v)}" if r < 0.5 else str(int(v))))
    out["monthly_income_ugx"] = inc

    # one household size written as a word (three), one negative
    out["household_size"] = out["household_size"].astype(object)
    out.loc[4, "household_size"] = "three"
    out.loc[17, "household_size"] = -3

    # water access spelt many ways
    w = {"yes": ["yes", "Yes", "Y", "y"], "no": ["no", "No", "N", "n"]}
    out["has_water"] = [rng.choice(w[v]) for v in df["has_water"]]

    # stray spaces in crop names
    out["main_crop"] = [f" {c}" if rng.random() < 0.2 else c for c in df["main_crop"]]

    # three duplicate rows
    dup = out.iloc[[2, 9, 25]]
    out = pd.concat([out, dup], ignore_index=True)
    out.to_csv(DATA / "survey-messy.csv", index=False)


def sales_daily():
    rng = np.random.default_rng(11)
    dates = pd.date_range("2024-01-01", "2025-12-31", freq="D")
    t = np.arange(len(dates))
    shops = []
    for i in range(12):
        shops.append({
            "shop": f"S{i + 1:02d}",
            "size": rng.choice([40, 70, 120, 200], p=[0.3, 0.3, 0.25, 0.15]),
            "weekend": rng.choice([0.7, 1.0, 1.5], p=[0.25, 0.4, 0.35]),
            "trend": rng.normal(0.02, 0.03),
            "promo_lift": rng.choice([1.1, 1.3, 1.6], p=[0.3, 0.4, 0.3]),
            "noise": rng.choice([0.08, 0.15, 0.3], p=[0.4, 0.4, 0.2]),
        })
    rows = []
    for s in shops:
        weekly = np.where(dates.dayofweek >= 5, s["weekend"], 1.0)
        yearly = 1 + 0.2 * np.sin(2 * np.pi * (dates.dayofyear - 80) / 365.25)
        promo = (rng.random(len(dates)) < 0.08).astype(int)
        lam = s["size"] * weekly * yearly * (1 + s["trend"] * t / 365) * np.where(promo == 1, s["promo_lift"], 1.0)
        units = np.maximum(0, np.round(lam * rng.lognormal(0, s["noise"], len(dates)))).astype(int)
        price = np.round(rng.normal(12.5, 0.4, len(dates)) * (1 - 0.05 * promo), 2)
        df = pd.DataFrame({"date": dates, "shop": s["shop"], "units_sold": units, "unit_price": price, "promo": promo})
        rows.append(df)
    out = pd.concat(rows, ignore_index=True).sort_values(["date", "shop"]).reset_index(drop=True)
    # a few missing days, and some missing prices
    drop = rng.choice(out.index, size=40, replace=False)
    out = out.drop(index=drop).reset_index(drop=True)
    out.loc[rng.choice(out.index, size=60, replace=False), "unit_price"] = np.nan
    out["date"] = out["date"].dt.strftime("%Y-%m-%d")
    out.to_csv(DATA / "sales-daily.csv", index=False)


def customer_churn():
    rng = np.random.default_rng(7)
    n = 1800
    contract = rng.choice(["month-to-month", "one-year", "two-year"], n, p=[0.55, 0.25, 0.20])
    tenure = np.where(contract == "month-to-month", rng.integers(1, 36, n),
                      np.where(contract == "one-year", rng.integers(6, 60, n), rng.integers(12, 72, n)))
    charge = np.round(rng.normal(55, 18, n).clip(15, 120), 2)
    calls = rng.poisson(np.where(contract == "month-to-month", 1.8, 1.0))
    usage = np.round(rng.gamma(4, 18, n), 1)
    payment = rng.choice(["card", "bank transfer", "mobile money", "cash"], n, p=[0.35, 0.25, 0.3, 0.1])
    region = rng.choice(["North", "East", "West", "Central"], n)
    z = (-2.5 + 1.1 * (contract == "month-to-month") - 0.9 * (contract == "two-year")
         - 0.03 * tenure + 0.35 * calls + 0.015 * (charge - 55) + 0.25 * (payment == "cash"))
    p = 1 / (1 + np.exp(-z))
    churned = (rng.random(n) < p).astype(int)
    reasons = rng.choice(["price", "service", "moved", "competitor"], n, p=[0.4, 0.3, 0.1, 0.2])
    df = pd.DataFrame({
        "customer_id": [f"C{i:05d}" for i in range(1, n + 1)],
        "region": region, "contract": contract, "payment_method": payment,
        "tenure_months": tenure, "monthly_charge": charge, "support_calls": calls, "usage_gb": usage,
        "cancellation_reason": np.where(churned == 1, reasons, ""),  # leaks the target
        "churned": churned,
    })
    df.loc[rng.choice(n, 90, replace=False), "usage_gb"] = np.nan
    df.loc[rng.choice(n, 40, replace=False), "payment_method"] = ""
    df = pd.concat([df, df.sample(12, random_state=1)], ignore_index=True)
    df.to_csv(DATA / "customer-churn.csv", index=False)


def support_tickets():
    rng = np.random.default_rng(3)
    t = {
        "billing": ["I was charged twice for {x}", "my invoice for {x} looks wrong", "please refund the payment for {x}",
                    "the price on my bill is higher than the plan for {x}", "I cannot see my receipt for {x}"],
        "login": ["I cannot log in to my account after {x}", "the password reset email for {x} never arrives",
                  "my account is locked after {x}", "the app keeps signing me out when I try {x}", "I forgot my password and {x}"],
        "delivery": ["my parcel for {x} has not arrived", "the courier left {x} at the wrong address",
                     "delivery of {x} is three days late", "tracking for {x} has not changed", "the box with {x} was damaged"],
        "technical": ["the app crashes when I open {x}", "the page for {x} will not load", "I get an error message when I save {x}",
                      "{x} is very slow on my phone", "the screen freezes during {x}"],
    }
    fill = ["the monthly plan", "my last order", "the update", "last week", "the new phone", "checkout", "the report", "my profile",
            "the camera feature", "the second payment", "my subscription", "the upgrade"]
    openers = ["", "Hello, ", "Hi team, ", "Urgent: ", "Please help. ", "Good morning, "]
    rows = []
    for k in range(480):
        cat = rng.choice(list(t))
        msg = rng.choice(openers) + rng.choice(t[cat]).format(x=rng.choice(fill))
        if rng.random() < 0.15:  # noise: a message from another category
            msg += ". Also " + rng.choice(t[rng.choice(list(t))]).format(x=rng.choice(fill))
        rows.append((f"T{k + 1:04d}", msg, cat))
    pd.DataFrame(rows, columns=["ticket_id", "text", "category"]).to_csv(DATA / "support-tickets.csv", index=False)


def clinic_visits():
    rng = np.random.default_rng(21)
    n = 1400
    district = rng.choice(["Gulu", "Arua", "Mbale", "Hoima", "Kasese"], n)
    clinic = [f"{d[:3].upper()}-{rng.integers(1, 5)}" for d in district]
    age = np.round(rng.gamma(2.2, 14, n).clip(0, 90)).astype(int)
    sex = rng.choice(["female", "male"], n, p=[0.57, 0.43])
    dist = np.round(rng.gamma(2.0, 3.5, n), 1)
    reason = rng.choice(["malaria", "respiratory", "maternal", "injury", "diarrhoea", "other"], n, p=[0.28, 0.2, 0.15, 0.1, 0.12, 0.15])
    month = rng.integers(1, 13, n)
    wet = np.isin(month, [3, 4, 5, 9, 10, 11])
    wait = np.round(rng.gamma(3, 18, n) * (1 + 0.3 * wet) * (1 + 0.15 * (age < 5))).astype(int)
    z = (-2.6 + 1.2 * (reason == "maternal") + 0.9 * (reason == "injury") + 0.03 * (age - 30).clip(0) / 3
         + 0.06 * dist + 0.01 * (wait - 50) + 0.5 * wet)
    referred = (rng.random(n) < 1 / (1 + np.exp(-z))).astype(int)
    df = pd.DataFrame({"visit_id": [f"V{i:05d}" for i in range(1, n + 1)], "district": district, "clinic": clinic, "month": month,
                       "age": age, "sex": sex, "distance_km": dist, "reason": reason, "wait_minutes": wait, "referred": referred})
    df.loc[rng.choice(n, 70, replace=False), "distance_km"] = np.nan
    df.loc[rng.choice(n, 25, replace=False), "wait_minutes"] = -1  # sentinel for "not recorded"
    df.loc[rng.choice(n, 30, replace=False), "sex"] = ""
    df.to_csv(DATA / "clinic-visits.csv", index=False)


def school_attendance():
    rng = np.random.default_rng(34)
    n = 1500
    district = rng.choice(["Gulu", "Arua", "Mbale", "Hoima", "Kasese"], n)
    school = [f"{d[:3].upper()}-S{rng.integers(1, 7)}" for d in district]
    grade = rng.integers(1, 8, n)
    sex = rng.choice(["girl", "boy"], n)
    term = rng.choice(["Term 1", "Term 2", "Term 3"], n)
    dist = np.round(rng.gamma(2.0, 2.0, n), 1)
    meals = rng.choice(["yes", "no"], n, p=[0.45, 0.55])
    band = rng.choice(["low", "middle", "high"], n, p=[0.5, 0.35, 0.15])
    att = (0.84 - 0.02 * dist + 0.06 * (meals == "yes") + 0.04 * (band == "high") - 0.03 * (band == "low")
           - 0.03 * ((sex == "girl") & (grade >= 5)) - 0.02 * (term == "Term 3") + rng.normal(0, 0.08, n)).clip(0.2, 1.0)
    passed = (rng.random(n) < 1 / (1 + np.exp(-(8 * (att - 0.75) + 0.1 * (grade - 4) * 0 + rng.normal(0, 0.5, n))))).astype(int)
    df = pd.DataFrame({"student_id": [f"P{i:05d}" for i in range(1, n + 1)], "district": district, "school": school, "grade": grade,
                       "sex": sex, "term": term, "distance_km": dist, "meals_programme": meals, "household_income_band": band,
                       "attendance_rate": np.round(att, 3), "passed": passed})
    df.loc[rng.choice(n, 90, replace=False), "household_income_band"] = ""
    df.loc[rng.choice(n, 40, replace=False), "attendance_rate"] = np.nan
    df.to_csv(DATA / "school-attendance.csv", index=False)


def market_prices():
    rng = np.random.default_rng(55)
    months = pd.date_range("2021-01-01", periods=60, freq="MS")
    markets = ["Gulu", "Arua", "Mbale", "Hoima", "Kasese", "Lira", "Mbarara", "Jinja"]
    base = {"maize": 1200, "beans": 3000, "cassava": 900, "rice": 4200}
    fuel = 4000 + np.cumsum(rng.normal(15, 60, 60))
    rain = np.round(np.clip(90 + 70 * np.sin(2 * np.pi * (months.month - 3) / 6) + rng.normal(0, 25, 60), 0, None), 1)
    rows = []
    for m_i, m in enumerate(markets):
        offset = rng.normal(1, 0.06)
        for c, b in base.items():
            shock = np.cumsum(rng.normal(0, 0.02, 60))
            for i, d in enumerate(months):
                season = 1 + (0.12 * np.cos(2 * np.pi * (d.month - 2) / 12) if c in ("maize", "beans") else 0.03)
                price = b * offset * season * np.exp(shock[i]) * (1 + 0.00006 * (fuel[i] - 4000)) * (1 + 0.0003 * (i))
                rows.append((m, c, d.strftime("%Y-%m-%d"), round(price / 10) * 10, rain[i], round(fuel[i])))
    df = pd.DataFrame(rows, columns=["market", "commodity", "month", "price_ugx_per_kg", "rainfall_mm", "fuel_price_ugx"])
    df.loc[rng.choice(len(df), 60, replace=False), "price_ugx_per_kg"] = np.nan
    df.to_csv(DATA / "market-prices.csv", index=False)


if __name__ == "__main__":
    survey_messy()
    sales_daily()
    customer_churn()
    support_tickets()
    clinic_visits()
    school_attendance()
    market_prices()
    for f in sorted(DATA.glob("*.csv")):
        print(f"{f.name:28s} {len(pd.read_csv(f)):6d} rows")
