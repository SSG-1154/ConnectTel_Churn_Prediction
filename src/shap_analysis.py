
import os
import joblib
import pandas as pd
import shap
import matplotlib.pyplot as plt

# Create reports folder
os.makedirs("reports", exist_ok=True)

# Load dataset
df = pd.read_csv(
    "data/raw/WA_Fn-UseC_-Telco-Customer-Churn.csv"
)

# Data cleaning
df["TotalCharges"] = pd.to_numeric(
    df["TotalCharges"], errors="coerce"
)

df = df.drop(columns=["customerID"])
df["Churn"] = df["Churn"].map({"Yes": 1, "No": 0})

X = df.drop(columns=["Churn"])
y = df["Churn"]

# Load trained model
model = joblib.load("models/best_churn_model.pkl")

# Get preprocessing and classifier
preprocessor = model.named_steps["preprocessor"]
classifier = model.named_steps["classifier"]

# Transform data
X_transformed = preprocessor.transform(X)

# Use a manageable sample
X_sample = X_transformed[:200]

# Get feature names
feature_names = preprocessor.get_feature_names_out()

# Convert to DataFrame
X_sample_df = pd.DataFrame(
    X_sample.toarray() if hasattr(X_sample, "toarray") else X_sample,
    columns=feature_names
)

# SHAP explainer
explainer = shap.LinearExplainer(
    classifier,
    X_sample_df
)

shap_values = explainer(X_sample_df)

# Summary plot
plt.figure()
shap.summary_plot(
    shap_values,
    X_sample_df,
    show=False,
    max_display=15
)

plt.tight_layout()
plt.savefig(
    "reports/shap_summary.png",
    dpi=300,
    bbox_inches="tight"
)
plt.close()

# Bar plot
plt.figure()
shap.plots.bar(
    shap_values,
    max_display=15,
    show=False
)

plt.tight_layout()
plt.savefig(
    "reports/shap_bar.png",
    dpi=300,
    bbox_inches="tight"
)
plt.close()

print("SHAP Analysis Completed Successfully!")
print("Saved: reports/shap_summary.png")
print("Saved: reports/shap_bar.png")
