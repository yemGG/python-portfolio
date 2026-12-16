"""
Feature prioritization score for a banking app homepage redesign.

Recreates the method I used during my CX/UX internship, on SYNTHETIC data
(no real bank data is included). Each menu item gets a score built from:
  - total clicks (volume)
  - unique users (reach)
  - clicks per user (stickiness)
Each metric is normalized with an exponential CDF, 1 - exp(-x / mean), which
squashes long-tailed usage data into 0..1 so a few huge items don't dominate.
The weighted sum ranks items into homepage tiers.
"""
import argparse
import numpy as np
import pandas as pd

MENU = [
    "Account Summary", "Money Transfer (EFT)", "FAST Payment", "Bill Payment",
    "Card Statements", "Credit Card Payment", "Loan Application", "Loan Repayment",
    "FX Buy/Sell", "Gold Account", "Investment Funds", "Stock Trading",
    "Tax Payment", "SGK Payment", "Payroll Upload", "POS Reports",
    "Cheque Inquiry", "Letter of Guarantee", "Foreign Trade", "Account Statement PDF",
    "User Management", "Approval Queue", "Limit Change", "Notifications",
    "Branch/ATM Finder", "Campaigns", "Document Center", "Profile Settings",
]
SEGMENTS = ["Retail", "Corporate"]
WEIGHTS = {"clicks": 0.4, "unique_users": 0.4, "clicks_per_user": 0.2}


def make_synthetic_data(seed: int = 42) -> pd.DataFrame:
    rng = np.random.default_rng(seed)
    rows = []
    for seg in SEGMENTS:
        for item in MENU:
            users = int(rng.lognormal(mean=8.5, sigma=1.3))
            cpu = float(np.clip(rng.lognormal(mean=1.2, sigma=0.6), 1, 40))
            rows.append({"segment": seg, "menu_item": item,
                         "unique_users": users, "clicks": int(users * cpu)})
    return pd.DataFrame(rows)


def exp_norm(x: pd.Series) -> pd.Series:
    return 1 - np.exp(-x / x.mean())


def score(df: pd.DataFrame) -> pd.DataFrame:
    df = df.copy()
    df["clicks_per_user"] = df["clicks"] / df["unique_users"]
    parts = []
    for seg, g in df.groupby("segment"):
        g = g.copy()
        g["score"] = sum(w * exp_norm(g[col]) for col, w in WEIGHTS.items())
        g["rank"] = g["score"].rank(ascending=False, method="first").astype(int)
        g["tier"] = pd.cut(g["rank"], bins=[0, 6, 14, len(g)],
                           labels=["Homepage", "One tap away", "Menu only"])
        parts.append(g)
    return pd.concat(parts).sort_values(["segment", "rank"])


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--csv", help="optional CSV with segment,menu_item,clicks,unique_users")
    ap.add_argument("--out", default="priority_scores.csv")
    args = ap.parse_args()
    df = pd.read_csv(args.csv) if args.csv else make_synthetic_data()
    res = score(df)
    res.to_csv(args.out, index=False)
    pd.set_option("display.width", 120)
    for seg, g in res.groupby("segment"):
        print(f"\n=== {seg}: top 10 ===")
        print(g.head(10)[["rank", "menu_item", "clicks", "unique_users",
                          "clicks_per_user", "score", "tier"]].round(3).to_string(index=False))
    print(f"\nSaved full table to {args.out}")


if __name__ == "__main__":
    main()
