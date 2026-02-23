# ==========================================
# MARKETING FUNNEL ANALYSIS PROJECT
# ==========================================

import pandas as pd
import matplotlib.pyplot as plt
import os

# -----------------------------
# STEP 0: CREATE OUTPUT FOLDER
# -----------------------------

os.makedirs("output", exist_ok=True)

# -----------------------------
# STEP 1: LOAD DATA
# -----------------------------

df = pd.read_csv("data/bank-full.csv", sep=";")

print("Dataset Loaded Successfully ✅")
print("Dataset Shape:", df.shape)

# -----------------------------
# STEP 2: DATA CHECKING
# -----------------------------

print("\n--- Missing Values ---")
print(df.isnull().sum())

# -----------------------------
# STEP 3: FUNNEL CALCULATION
# -----------------------------

total = len(df)
contacted = df[df["campaign"] > 0].shape[0]
converted = df[df["y"] == "yes"].shape[0]

conversion_rate = (converted / total) * 100

print("\n--- FUNNEL NUMBERS ---")
print("Total Customers:", total)
print("Contacted Customers:", contacted)
print("Converted Customers:", converted)
print("Overall Conversion Rate: {:.2f}%".format(conversion_rate))

# -----------------------------
# STEP 4: SEGMENTATION ANALYSIS
# -----------------------------

# Conversion by Job
job_conv = pd.crosstab(df["job"], df["y"])
job_conv["rate"] = (
    job_conv["yes"] /
    (job_conv["yes"] + job_conv["no"])
) * 100
job_conv = job_conv.sort_values(by="rate", ascending=False)

# Conversion by Month
month_conv = pd.crosstab(df["month"], df["y"])
month_conv["rate"] = (
    month_conv["yes"] /
    (month_conv["yes"] + month_conv["no"])
) * 100
month_conv = month_conv.sort_values(by="rate", ascending=False)

# Conversion by Age Group
df["age_group"] = pd.cut(
    df["age"],
    bins=[18, 30, 40, 50, 60, 100],
    labels=["18-30", "31-40", "41-50", "51-60", "60+"]
)

age_conv = pd.crosstab(df["age_group"], df["y"])
age_conv["rate"] = (
    age_conv["yes"] /
    (age_conv["yes"] + age_conv["no"])
) * 100

print("\n--- BUSINESS INSIGHTS ---")
print("Top Converting Job:", job_conv["rate"].idxmax())
print("Best Performing Month:", month_conv["rate"].idxmax())
print("Best Converting Age Group:", age_conv["rate"].idxmax())

# -----------------------------
# STEP 5: DASHBOARD (ALL CHARTS ONE SCREEN)
# -----------------------------

fig, axes = plt.subplots(2, 2, figsize=(14, 9))

# 1️⃣ Funnel Chart
axes[0, 0].bar(
    ["Total", "Contacted", "Converted"],
    [total, contacted, converted]
)
axes[0, 0].set_title("Marketing Funnel")

# 2️⃣ Overall Conversion Pie
conversion_counts = df["y"].value_counts()
axes[0, 1].pie(
    conversion_counts,
    labels=conversion_counts.index,
    autopct='%1.1f%%'
)
axes[0, 1].set_title("Overall Conversion")

# 3️⃣ Job Conversion Rate
axes[1, 0].bar(job_conv.index, job_conv["rate"])
axes[1, 0].tick_params(axis='x', rotation=45)
axes[1, 0].set_title("Conversion Rate by Job")

# 4️⃣ Month Conversion Rate
axes[1, 1].bar(month_conv.index, month_conv["rate"])
axes[1, 1].set_title("Conversion Rate by Month")

plt.tight_layout()

# -----------------------------
# STEP 6: SAVE DASHBOARD
# -----------------------------

plt.savefig("output/marketing_dashboard.png")

plt.show()

print("\nDashboard Saved Successfully in output folder ✅")
print("\nPROJECT COMPLETED SUCCESSFULLY 🚀🔥")