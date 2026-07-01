"""Generate realistic synthetic order/inventory data for the EOQ & Demand
Forecasting project. Mirrors a mid-size retail/distribution business with
multiple cities and SKUs, seasonal + festive demand spikes, and cost data
needed for EOQ / reorder-point calculations."""
import numpy as np
import pandas as pd

np.random.seed(42)

CITIES = ["Hyderabad", "Rajahmundry", "Vijayawada", "Vishakhapatnam", "Chennai", "Bengaluru"]
CATEGORIES = ["Sarees", "Lehengas", "Dress Materials", "Kurtis", "Blouses", "Dupattas"]

N_SKUS = 40
skus = []
for i in range(1, N_SKUS + 1):
    cat = np.random.choice(CATEGORIES)
    unit_cost = round(np.random.uniform(350, 4500), 2)
    skus.append({
        "SKU_ID": f"SKU{i:03d}",
        "Category": cat,
        "Unit_Cost_INR": unit_cost,
        "Ordering_Cost_INR": round(np.random.uniform(400, 900), 2),   # cost per purchase order (S)
        "Holding_Cost_Pct": round(np.random.uniform(0.14, 0.22), 3),  # % of unit cost held per year (for H)
        "Lead_Time_Days": int(np.random.choice([5, 7, 10, 14, 18])),
    })
sku_df = pd.DataFrame(skus)
sku_df["Holding_Cost_INR"] = round(sku_df["Unit_Cost_INR"] * sku_df["Holding_Cost_Pct"], 2)

# Daily order quantities: 180 days, 6 cities x 40 SKUs (sampled combos to stay realistic)
date_range = pd.date_range("2025-05-01", periods=180, freq="D")
rows = []
festive_windows = [(pd.Timestamp("2025-08-15"), pd.Timestamp("2025-09-10")),   # Rakhi/Ganesh
                    (pd.Timestamp("2025-10-01"), pd.Timestamp("2025-10-25"))]  # Dasara/Diwali run-up

for d in date_range:
    dow_factor = 1.35 if d.dayofweek in (5, 6) else 1.0  # weekend bump
    festive_factor = 1.0
    for start, end in festive_windows:
        if start <= d <= end:
            festive_factor = 1.9
    for city in CITIES:
        city_factor = {"Hyderabad": 1.4, "Rajahmundry": 1.2, "Vijayawada": 1.1,
                        "Vishakhapatnam": 1.0, "Chennai": 0.9, "Bengaluru": 0.8}[city]
        # each city transacts a random subset of SKUs each day
        active_skus = sku_df.sample(frac=0.35, random_state=hash((str(d), city)) % (2**32))
        for _, sku in active_skus.iterrows():
            base_demand = np.random.poisson(lam=3.2)
            qty = max(0, int(base_demand * dow_factor * festive_factor * city_factor
                              * np.random.uniform(0.7, 1.3)))
            if qty == 0:
                continue
            price = sku["Unit_Cost_INR"] * np.random.uniform(1.35, 1.65)  # retail markup
            rows.append({
                "Date": d, "City": city, "SKU_ID": sku["SKU_ID"], "Category": sku["Category"],
                "Order_Qty": qty, "Unit_Cost_INR": sku["Unit_Cost_INR"],
                "Selling_Price_INR": round(price, 2),
                "Revenue_INR": round(price * qty, 2),
                "Profit_INR": round((price - sku["Unit_Cost_INR"]) * qty, 2),
            })

orders_df = pd.DataFrame(rows)
orders_df.to_csv("/home/claude/proj1/data/daily_orders.csv", index=False)
sku_df.to_csv("/home/claude/proj1/data/sku_master.csv", index=False)
print(orders_df.shape, sku_df.shape)
print(orders_df.head())
