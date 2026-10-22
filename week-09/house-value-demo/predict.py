import sys
from pathlib import Path

import joblib 
import pandas as pd

ROOT = Path(__file__).parent
MODEL_PATH = ROOT / "models" / "model.joblib"

if not MODEL_PATH.exists():
    sys.exit("model.joblib not found. Run train.py first")

input_path = Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT / "data" / "sample_houses.csv"

if not input_path.exists():
    sys.exit(f"{input_path} not found")

model = joblib.load(MODEL_PATH)
data = pd.read_csv(input_path)

missing = set(model.feature_names_in_) - set(data.columns)
if missing:
    sys.exit(f"missing columns: {sorted(missing)}")

predictions = model.predict(data[model.feature_names_in_])
data["predicted_value"] = (predictions * 100_000).round().astype(int)

print(data.to_string(index=False))
