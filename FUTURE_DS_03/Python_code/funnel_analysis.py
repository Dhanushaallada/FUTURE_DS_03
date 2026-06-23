import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("Dataset/marketing_funnel.csv")

lead_counts = df["lead_type"].value_counts()

plt.figure(figsize=(8,5))
lead_counts.plot(kind="bar")

plt.title("Lead Type Distribution")
plt.xlabel("Lead Type")
plt.ylabel("Number of Leads")

plt.tight_layout()
plt.savefig("Dashboard/lead_type_distribution.png")
plt.show()