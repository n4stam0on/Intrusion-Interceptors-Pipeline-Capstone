
from pathlib import Path
import json
from explanation_provenance import verify_training_run

import joblib
import numpy as np
import pandas as pd
import shap
import matplotlib.pyplot as plt

# 1. Find our saved files
model_path = Path("results/random_forest/random_forest_model.joblib")
data_path = Path("data/processed/mqtt_iot_ids2020_biflow_split.npz")
provenance = verify_training_run(model_path, data_path)

# 2. Load the trained Random Forest
model = joblib.load(model_path)
print("Random Forest loaded!")

# 3. Load the prepared dataset
data = np.load(data_path, allow_pickle=False)
X_test = data["X_test"]

# Get the real names of our 27 network features
feature_names = data["feature_names"].tolist()
if X_test.shape[1] != len(feature_names) or not np.array_equal(model.classes_, np.arange(5)):
    raise ValueError("Unexpected feature or model class order")
if data["class_names"].tolist() != ["normal", "scan_A", "scan_sU", "sparta", "mqtt_bruteforce"]:
    raise ValueError("Unexpected dataset class order")

# 4. Select 50 test records to explain
# 4. Select 10 test records from each of the 5 classes
y_test = data["y_test"]

rng = np.random.default_rng(42)
selected_indices = []

for class_id in np.unique(y_test):
    class_indices = np.where(y_test == class_id)[0]
    chosen = rng.choice(class_indices, size=10, replace=False)
    selected_indices.extend(chosen)

sample = pd.DataFrame(X_test[selected_indices], columns=feature_names)

print("Selected 10 records from each class.")

# 5. Create the SHAP explainer
print("Calculating SHAP values...")
explainer = shap.TreeExplainer(model)
shap_values = explainer(sample)

# 6. Calculate overall feature importance
values = np.abs(shap_values.values).mean(axis=(0, 2))

importance = pd.DataFrame({
    "feature": feature_names,
    "importance": values
})

importance = importance.sort_values("importance", ascending=False)

# 7. Save the results
output_dir = Path("results/shap")
output_dir.mkdir(parents=True, exist_ok=True)
with (output_dir / "run_config.json").open("w", encoding="utf-8") as handle:
    json.dump({**provenance, "random_state": 42,
               "selected_test_indices": [int(i) for i in selected_indices],
               "feature_names": feature_names, "class_names": data["class_names"].tolist(),
               "sampling": "10 records per class; class-balanced explanation subset, not population weighting"},
              handle, indent=2)

importance.to_csv(output_dir / "feature_importance.csv", index=False)

# Explain each model output over the same 50 class-balanced test records.
# This is output-class attribution, not a full-population estimate.
class_rows = []
for class_id, class_name in enumerate(data["class_names"].tolist()):
    class_importance = np.abs(shap_values.values[:, :, class_id]).mean(axis=0)
    class_rows.extend({"output_class": class_name, "feature": feature,
                       "mean_absolute_shap": float(value)}
                      for feature, value in zip(feature_names, class_importance))
pd.DataFrame(class_rows).sort_values(
    ["output_class", "mean_absolute_shap"], ascending=[True, False]
).to_csv(output_dir / "class_feature_importance.csv", index=False)

# 8. Create a chart of the 15 most important features
top_features = importance.head(15).sort_values("importance")

plt.figure(figsize=(10, 7))
plt.barh(top_features["feature"], top_features["importance"])
plt.xlabel("Mean absolute SHAP value")
plt.title("Random Forest SHAP - Top 15 Features\n10 Test Records per Class (50 Total)")
plt.tight_layout()
plt.savefig(output_dir / "feature_importance.png")
plt.close()

print("SHAP completed!")
print(importance.head(15))
print("Results saved in results/shap/")
