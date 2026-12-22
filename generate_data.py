import os
import numpy as np
import pandas as pd


def make_dataset():
    rng = np.random.default_rng(42)

    groups = [
        (50, 26, 6, 26, 6, 78, 9),
        (55, 44, 9, 55, 9, 49, 8),
        (52, 33, 6, 86, 11, 82, 9),
        (48, 42, 10, 88, 12, 18, 8),
        (45, 48, 11, 27, 7, 21, 9),
    ]

    rows = []
    cid = 1001

    for count, age_m, age_s, inc_m, inc_s, spend_m, spend_s in groups:
        for _ in range(count):
            age = int(np.clip(rng.normal(age_m, age_s), 18, 70))
            income = round(float(np.clip(rng.normal(inc_m, inc_s), 15, 137)), 1)
            spend = int(np.clip(rng.normal(spend_m, spend_s), 1, 99))
            gender = str(rng.choice(["Female", "Male"], p=[0.54, 0.46]))
            rows.append(
                {
                    "CustomerID": f"C{cid}",
                    "Gender": gender,
                    "Age": age,
                    "AnnualIncome": income,
                    "SpendingScore": spend,
                }
            )
            cid += 1

    df = pd.DataFrame(rows).sample(frac=1, random_state=42).reset_index(drop=True)

    df.loc[[12, 87], "AnnualIncome"] = np.nan
    df.loc[[45], "Age"] = np.nan
    df.loc[[133], "SpendingScore"] = np.nan
    df.loc[[64], "Gender"] = np.nan

    dups = df.iloc[[10, 50, 120]].copy()
    df = pd.concat([df, dups], ignore_index=True)

    os.makedirs("data", exist_ok=True)
    df.to_csv("data/customers.csv", index=False)
    print(f"Saved data/customers.csv with {len(df)} rows")


if __name__ == "__main__":
    make_dataset()
