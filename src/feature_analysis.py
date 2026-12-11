
import joblib
import pandas as pd
import matplotlib.pyplot as plt

# Load trained model
model = joblib.load("models/best_churn_model.pkl")

# Get preprocessing and classifier
preprocessor = model.named_steps["preprocessor"]
classifier = model.named_steps["classifier"]

# Get transformed feature names
feature_names = preprocessor.get_feature_names_out()

# Get Logistic Regression coefficients
coefficients = classifier.coef_[0]

# Create feature importance DataFrame
importance_df = pd.DataFrame({
    "Feature": feature_names,
    "Importance": coefficients
})

# Sort by absolute importance
importance_df["Absolute_Importance"] = (
    importance_df["Importance"].abs()
)

importance_df = importance_df.sort_values(
    by="Absolute_Importance",
    ascending=False
)

# Display top 15 features
print("\nTOP 15 IMPORTANT FEATURES")
print(importance_df.head(15).to_string(index=False))

# Save results
importance_df.to_csv(
    "reports/feature_importance.csv",
    index=False
)

# Plot top 15 features
top_features = importance_df.head(15).sort_values(
    by="Importance"
)

plt.figure(figsize=(10, 7))
plt.barh(
    top_features["Feature"],
    top_features["Importance"]
)
plt.title("Top 15 Customer Churn Factors")
plt.xlabel("Logistic Regression Coefficient")
plt.ylabel("Features")
plt.tight_layout()

plt.savefig(
    "reports/feature_importance.png",
    dpi=300
)

plt.show()

print("\nFeature analysis completed successfully!")
