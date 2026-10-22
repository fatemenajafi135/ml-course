"""Train the house value model and save everything the app needs.

Run from this folder:  python train.py
Writes models/model.joblib, models/metrics.json and images/*.png.
"""
import json
from pathlib import Path

import joblib
import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import sklearn
from sklearn.datasets import fetch_california_housing
from sklearn.ensemble import RandomForestRegressor
from sklearn.impute import SimpleImputer
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_squared_error, r2_score
from sklearn.model_selection import cross_val_score, train_test_split
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import StandardScaler

ROOT = Path(__file__).parent
RANDOM_STATE = 42


def make_pipeline(model):
    return Pipeline([
        ("imputer", SimpleImputer(strategy="median")),
        ("scaler", StandardScaler()),
        ("model", model),
    ])


def rmse(y_true, y_pred):
    return mean_squared_error(y_true, y_pred) ** 0.5


X, y = fetch_california_housing(return_X_y=True, as_frame=True)
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=RANDOM_STATE
)

candidates = {
    "Linear Regression (baseline)": make_pipeline(LinearRegression()),
    "Random Forest": make_pipeline(RandomForestRegressor(
        n_estimators=100, max_depth=10, random_state=RANDOM_STATE, n_jobs=-1
    )),
}

# Model choice uses cross-validation on the training set only.
results = {}
for name, pipe in candidates.items():
    scores = cross_val_score(
        pipe, X_train, y_train, cv=5, scoring="neg_root_mean_squared_error"
    )
    results[name] = {"cv_rmse": round(float(-scores.mean()), 3)}
    print(f"{name}: CV RMSE {-scores.mean():.3f}")

# The test set is used once, at the end, for the two finished models.
for name, pipe in candidates.items():
    pipe.fit(X_train, y_train)
    pred = pipe.predict(X_test)
    results[name]["test_rmse"] = round(float(rmse(y_test, pred)), 3)
    results[name]["test_r2"] = round(float(r2_score(y_test, pred)), 3)
    print(f"{name}: test RMSE {results[name]['test_rmse']}, R2 {results[name]['test_r2']}")

final = candidates["Random Forest"]
pred = final.predict(X_test)

# Where does the final model fail? Block groups at the 5.0 ($500,000) cap.
capped = y_test >= 5.0
errors = {
    "capped_share_pct": round(float(capped.mean() * 100), 1),
    "rmse_not_capped": round(float(rmse(y_test[~capped], pred[~capped])), 3),
    "rmse_capped": round(float(rmse(y_test[capped], pred[capped])), 3),
    "mean_pred_capped": round(float(pred[capped].mean()), 2),
}
print("error analysis:", errors)

models_dir = ROOT / "models"
models_dir.mkdir(exist_ok=True)
joblib.dump(final, models_dir / "model.joblib", compress=3)

metrics = {
    "model": "RandomForestRegressor(n_estimators=100, max_depth=10)",
    "n_train": int(len(X_train)),
    "n_test": int(len(X_test)),
    "features": list(X.columns),
    "results": results,
    "error_analysis": errors,
    "scikit_learn_version": sklearn.__version__,
}
(models_dir / "metrics.json").write_text(json.dumps(metrics, indent=2) + "\n")

# A few real rows (target removed) so predict.py has something to run on.
data_dir = ROOT / "data"
data_dir.mkdir(exist_ok=True)
X_test.head(8).round(3).to_csv(data_dir / "sample_houses.csv", index=False)

# Figures for the README.
images_dir = ROOT / "images"
images_dir.mkdir(exist_ok=True)

fig, ax = plt.subplots(figsize=(5.5, 5))
ax.scatter(y_test, pred, s=6, alpha=0.35, color="#20295c")
ax.plot([0, 5], [0, 5], color="#ff6600", linewidth=2, label="perfect prediction")
ax.set_xlabel("actual median house value ($100,000)")
ax.set_ylabel("predicted ($100,000)")
ax.set_title("Predicted vs actual on the test set")
ax.legend(loc="upper left")
fig.tight_layout()
fig.savefig(images_dir / "predicted_vs_actual.png", dpi=130)
plt.close(fig)

importances = pd.Series(
    final.named_steps["model"].feature_importances_, index=X.columns
).sort_values()
fig, ax = plt.subplots(figsize=(5.5, 3.6))
importances.plot(kind="barh", ax=ax, color="#20295c")
ax.set_xlabel("feature importance")
ax.set_title("What the Random Forest relies on")
fig.tight_layout()
fig.savefig(images_dir / "feature_importance.png", dpi=130)
plt.close(fig)

print("saved model, metrics, sample data and figures")
