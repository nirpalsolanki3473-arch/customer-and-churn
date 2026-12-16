# Supply chain project (Walmart M5 data)
# keep these 3 files in the same folder:
#   sales_train_evaluation.csv, calendar.csv, sell_prices.csv
import numpy as np
import pandas as pd

sales = pd.read_csv("sales_train_evaluation.csv")
cal = pd.read_csv("calendar.csv")
prices = pd.read_csv("sell_prices.csv")

days = [c for c in sales.columns if c.startswith("d_")]
# some copies of calendar.csv have no "d" column
cal["d"] = ["d_" + str(i + 1) for i in range(len(cal))]
cal = cal.iloc[:len(days)]

# daily total for each store (much smaller than 59M rows)
daily = sales.groupby("store_id")[days].sum().T
daily.index.name = "d"
daily = daily.reset_index().melt(id_vars="d", var_name="store_id", value_name="units")
daily = daily.merge(cal[["d", "date", "weekday"]], on="d")
daily[["date", "weekday", "store_id", "units"]].to_csv("daily_sales.csv", index=False)

# safety stock: last 364 days, 7 day lead time, z = 1.65 (about 95% service level)
lead_time = 7
z = 1.65
last = sales[days[-364:]].to_numpy()
risk = sales[["item_id", "store_id"]].copy()
risk["avg_daily"] = last.mean(axis=1)
risk["std_daily"] = last.std(axis=1, ddof=1)
risk["safety_stock"] = np.ceil(z * risk["std_daily"] * np.sqrt(lead_time))
risk["reorder_point"] = np.ceil(risk["avg_daily"] * lead_time + risk["safety_stock"])

# how many days in a row (up to today) with no sale
sold = last[:, ::-1] > 0
risk["zero_days"] = np.where(sold.any(axis=1), sold.argmax(axis=1), last.shape[1])

# average sales before the zero streak started
before = [row[:len(row) - n].mean() if n < len(row) else 0
          for row, n in zip(last, risk["zero_days"])]
risk["check_stock"] = np.where((risk["zero_days"] >= 7) & (np.array(before) >= 1), "Yes", "No")

# ABC class using revenue of the last 364 days
recent = cal.iloc[-364:]
long = sales[["item_id", "store_id"] + list(recent["d"])].melt(
    id_vars=["item_id", "store_id"], var_name="d", value_name="units")
long = long.merge(recent[["d", "wm_yr_wk"]], on="d")
long = long.merge(prices, on=["store_id", "item_id", "wm_yr_wk"], how="left")
long["revenue"] = long["units"] * long["sell_price"]
rev = long.groupby(["item_id", "store_id"], as_index=False)["revenue"].sum()

risk = risk.merge(rev, on=["item_id", "store_id"]).sort_values("revenue", ascending=False)
share_before = (risk["revenue"].cumsum() - risk["revenue"]) / risk["revenue"].sum()
risk["abc"] = np.select([share_before < 0.80, share_before < 0.95], ["A", "B"], "C")
risk.to_csv("inventory_risk.csv", index=False)

print(daily.groupby("weekday")["units"].sum() / daily.groupby("weekday")["date"].nunique())
print("A class items to check:", ((risk["abc"] == "A") & (risk["check_stock"] == "Yes")).sum())
