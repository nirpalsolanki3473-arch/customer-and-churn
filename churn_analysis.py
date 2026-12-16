import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("Telco-Customer-Churn.csv")

# TotalCharges is blank for customers who just joined, so I set it to 0
df["TotalCharges"] = pd.to_numeric(df["TotalCharges"], errors="coerce").fillna(0)
df["ChurnFlag"] = (df["Churn"] == "Yes").astype(int)
print("Churn rate %:", round(df["ChurnFlag"].mean() * 100, 2))

# one chart for each factor
for col in ["Contract", "PaymentMethod", "InternetService"]:
    rate = df.groupby(col)["ChurnFlag"].mean().mul(100).sort_values()
    print(rate.round(2))
    rate.plot(kind="barh", title=f"Churn % by {col}")
    plt.tight_layout()
    plt.savefig(f"churn_by_{col}.png")
    plt.close()
